<h1>Ekuivalensi Logis dan Hukum De Morgan</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Buku "Ekuivalensi Logis dan Hukum De Morgan" membahas hukum-hukum penyetaraan proposisional dan manipulasi aljabar logika melalui 19 bab: pengertian ekuivalensi logis; hukum identitas dan dominasi; hukum idempoten; hukum negasi ganda; hukum komutatif; hukum asosiatif; hukum distributif; hukum De Morgan pertama; hukum De Morgan kedua; hukum absorpsi; hukum implikasi menjadi disjungsi; menyederhanakan rumus; membuktikan ekuivalensi tanpa tabel; penerapan penyederhanaan pada rangkaian; kesalahan umum ekuivalensi; latihan penyetaraan; soal cerita syarat majemuk; kajian kasus penyederhanaan aturan; serta prinsip dualitas dan reduksi perangkai. Buku-buku lain dalam rumpun 01. Logika Proposisional, yaitu Buku 04 ("Implikasi dan Biimplikasi" sebagai definisi dasar perangkai bersyarat), Buku 05 ("Tabel Kebenaran dan Keterpenuhan" yang membahas evaluasi tabel kebenaran dan SAT secara penuh), dan Buku 07 ("Bentuk Normal dan Fungsi Boolean" yang membahas DNF, CNF, dan fungsi Boolean secara formal), tetap menjadi bahasan masing-masing dan tidak diulang panjang lebar di sini. Pembahasan di luar 19 bab tersebut berada di luar cakupan buku ini.</p>

<details>
<summary><h2>Bab 1: Pengertian ekuivalensi logis</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan definisi semantik ekuivalensi logis, perbedaan lambang ekuivalen dengan biimplikasi, serta batas pemeriksaan nilai kebenaran.</p>

  <details>
  <summary><h3>A. Dua rumus bernilai sama</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kesamaan nilai kebenaran dua rumus majemuk untuk setiap penugasan atom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan syarat dua proposisi majemuk dikatakan memiliki nilai kebenaran yang identik pada seluruh kombinasi nilai atomiknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian penugasan nilai kebenaran (valuasi) pada variabel proposisional</li>
    <li>Makna dua rumus $A$ dan $B$ memiliki kolom hasil yang identik pada semua baris valuasi</li>
    <li>Perbedaan kesamaan sintaksis (bentuk tulisan) dengan kesamaan semantik (nilai kebenaran)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua rumus proposisional $A$ dan $B$ disebut ekuivalen secara logis apabila untuk setiap valuasi $v : \mathcal{V} \to \{B, S\}$, berlaku $v(A) = v(B)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Daftar seluruh variabel proposisional yang muncul pada $A$ dan $B$.</li>
    <li>Evaluasi nilai $A$ dan $B$ pada setiap kombinasi nilai kebenaran ($2^n$ baris untuk $n$ variabel).</li>
    <li>Pastikan tidak ada satu pun baris yang menghasilkan $v(A) \neq v(B)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bandingkan $A = p \land q$ dan $B = q \land p$. Pada keempat pasangan $(p, q) \in \{(B,B), (B,S), (S,B), (S,S)\}$, nilai $A$ berturut-turut $(B, S, S, S)$ dan nilai $B$ juga $(B, S, S, S)$. Karena seluruh baris identik, $A$ dan $B$ ekuivalen secara logis.</p>
  <ul>
    <li>Periksa apakah $p \lor S$ dan $p$ bernilai sama untuk kedua nilai $p \in \{B, S\}$! <strong>Kunci:</strong> Ya; saat $p = B$, keduanya $B$, dan saat $p = S$, keduanya $S$.</li>
    <li>Berikan satu contoh penugasan yang membuktikan $p \lor q$ tidak ekuivalen dengan $p \land q$! <strong>Kunci:</strong> Pada $(p, q) = (B, S)$, nilai $p \lor q = B$ sedangkan $p \land q = S$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menjelaskan konsep kesamaan nilai kebenaran sebagai dasar ekuivalensi. Algoritma konstruksi tabel kebenaran skala besar dan masalah keterpenuhan (SAT) dibahas pada Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi semantik seluruh bab berikutnya sebelum diperkenalkan lambang formal pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira dua rumus yang berbeda susunan huruf tidak mungkin bernilai sama.</li>
    <li>Cukup memeriksa satu atau dua baris saja lalu langsung menyimpulkan ekuivalen.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.). New York: McGraw-Hill.</p>

  </details>

  <details>
  <summary><h3>B. Lambang ekuivalen dan bedanya dengan biimplikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus membedakan simbol metalogika ekuivalensi ($\equiv$) dari perangkai objek biimplikasi ($\leftrightarrow$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan lambang $\equiv$ dengan tepat dan membedakannya dari perangkai biimplikasi $\leftrightarrow$ dalam konteks metalogika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti lambang $A \equiv B$ (dibaca 'A ekuivalen secara logis dengan B')</li>
    <li>Hubungan teorema: $A \equiv B$ jika dan hanya jika $A \leftrightarrow B$ merupakan tautologi</li>
    <li>Mengapa $\equiv$ bukan perangkai logis yang boleh dirangkai sebagai sub-rumus sembarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $A \equiv B$ menyatakan hubungan metalogika bahwa $A \leftrightarrow B$ selalu bernilai benar ($B$) pada seluruh penugasan kebenaran. Notasi lain yang lazim dalam beberapa buku teks adalah $A \Leftrightarrow B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk membuktikan $A \equiv B$ melalui biimplikasi, susun rumus $A \leftrightarrow B$.</li>
    <li>Tunjukkan bahwa kolom hasil $A \leftrightarrow B$ seluruhnya bernilai benar ($B$), yaitu sebuah tautologi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pernyataan $p \to q \equiv \neg p \lor q$ berarti rumus $(p \to q) \leftrightarrow (\neg p \lor q)$ selalu bernilai $B$ pada keempat baris nilai $(p, q)$. Sebaliknya, rumus $(p \land q) \leftrightarrow p$ bukan tautologi (salah saat $p = B, q = S$), sehingga tidak boleh ditulis $p \land q \equiv p$.</p>
  <ul>
    <li>Apakah benar menuliskan $(p \lor q) \equiv (q \lor p)$? Jelaskan alasan melalui tautologi biimplikasi! <strong>Kunci:</strong> Ya, karena $(p \lor q) \leftrightarrow (q \lor p)$ selalu bernilai $B$.</li>
    <li>Tuliskan satu perbedaan utama antara simbol $\equiv$ dan simbol $\leftrightarrow$! <strong>Kunci:</strong> $\leftrightarrow$ adalah perangkai logis di dalam rumus yang nilainya bisa benar atau salah, sedangkan $\equiv$ adalah pernyataan metalogika bahwa biimplikasi keduanya adalah tautologi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan perangkai biimplikasi secara berdiri sendiri (termasuk penggunaannya pada definisi matematika) dibahas pada Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan ketepatan notasi sebelum pembaca membaca contoh penyetaraan sederhana pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $p \equiv q \equiv r$ sambil memperlakukannya sebagai rumus yang diuji nilai kebenarannya di tabel kebenaran.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.).</p>

  </details>

  <details>
  <summary><h3>C. Contoh penyetaraan sederhana</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada contoh konkret ekuivalensi dua dan tiga proposisi dalam matematika dan bahasa sehari-hari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengenali pasangan rumus sederhana yang ekuivalen baik secara simbolik maupun dalam kalimat terstruktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ekuivalensi sederhana pada operasi negasi, konjungsi, dan disjungsi</li>
    <li>Penerjemahan kalimat bahasa Indonesia menjadi pasangan proposisi ekuivalen</li>
    <li>Sifat refleksif ($A \equiv A$), simetris ($A \equiv B \Rightarrow B \equiv A$), dan transitif ($A \equiv B \land B \equiv C \Rightarrow A \equiv C$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi ekuivalensi logis $\equiv$ merupakan relasi ekuivalensi dalam arti aljabar karena memenuhi sifat refleksif, simetris, dan transitif pada himpunan rumus proposisional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi proposisi atomik $p, q$ dari kalimat yang diberikan.</li>
    <li>Ubah bentuk verbal menjadi dua ekspresi simbolik berbeda.</li>
    <li>Gunakan sifat transitif untuk merangkai penyetaraan bertahap: $A \equiv B \equiv C$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kalimat 'Angka $x$ tidak kurang dari $5$' ($\neg(x < 5)$) ekuivalen dengan '$x$ lebih dari atau sama dengan $5$' ($x \ge 5$). Dalam bentuk rantai transitif: $\neg(x < 5) \equiv (x = 5 \lor x > 5) \equiv (x \ge 5)$.</p>
  <ul>
    <li>Tuliskan kalimat yang ekuivalen dengan negasi dari 'Suhu hari ini lebih dari $30^\circ\text{C}$'! <strong>Kunci:</strong> Suhu hari ini kurang dari atau sama dengan $30^\circ\text{C}$.</li>
    <li>Jika diketahui $A \equiv B$ dan $B \equiv C$, sifat apakah yang menjamin $A \equiv C$? <strong>Kunci:</strong> Sifat transitif relasi ekuivalensi logis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menyajikan contoh dasar sebagai pengenalan intuisi. Penyetaraan berbasis hukum bernama tertentu dimulai pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi simbolik subbab B dengan intuisi verbal sebelum menguji kebalikan (non-ekuivalensi) pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan negasi dari '$x > 5$' adalah '$x < 5$' (melupakan kasus batas $x = 5$).</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.). Boston, MA: Cengage Learning.</p>

  </details>

  <details>
  <summary><h3>D. Menguji non-ekuivalensi dengan contoh penyangkal</h3></summary>

  <p><strong>Catatan:</strong> Fokus membuktikan dua rumus tidak ekuivalen cukup dengan satu baris valuasi penyangkal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membantah klaim ekuivalensi yang salah secara efisien dengan menemukan satu contoh penyangkal (<em>counterexample</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip asimetri pembuktian: membuktikan $A \equiv B$ butuh semua baris, membantah $A \not\equiv B$ cukup $1$ baris</li>
    <li>Strategi mencari nilai $(p, q)$ yang membuat salah satu rumus bernilai $B$ dan lainnya $S$</li>
    <li>Penulisan kesimpulan $A \not\equiv B$ beserta bukti valuasinya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua rumus $A$ dan $B$ dinyatakan tidak ekuivalen ($A \not\equiv B$) apabila terdapat minimal satu valuasi $v$ sehingga $v(A) \neq v(B)$. Valuasi $v$ tersebut disebut contoh penyangkal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih satu sisi (misalnya rumus yang lebih sederhana) dan tetapkan agar bernilai $S$ atau $B$.</li>
    <li>Uji apakah nilai variabel tersebut menghasilkan nilai berbeda pada sisi lainnya.</li>
    <li>Laporkan pasangan nilai variabel dan hasil kedua sisi secara eksplisit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Apakah $p \to q$ ekuivalen dengan $q \to p$? Pilih valuasi $p = B$ dan $q = S$. Diperoleh $p \to q = (B \to S) = S$, sedangkan $q \to p = (S \to B) = B$. Karena hasilnya berbeda ($S \neq B$), maka $p \to q \not\equiv q \to p$.</p>
  <ul>
    <li>Temukan satu contoh penyangkal yang membuktikan $\neg(p \land q) \not\equiv \neg p \land \neg q$! <strong>Kunci:</strong> Untuk $p = B, q = S$: $\neg(B \land S) = B$, sedangkan $\neg B \land \neg S = S \land B = S$.</li>
    <li>Buktikan bahwa $p \to (q \to r) \not\equiv (p \to q) \to r$! <strong>Kunci:</strong> Untuk $p = S, q = B, r = S$: ruas kiri $S \to (B \to S) = S \to S = B$, ruas kanan $(S \to B) \to S = B \to S = S$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pencarian contoh penyangkal secara langsung. Pembuktian aljabar tanpa tabel dibahas penuh pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metode verifikasi Bab 1 agar pembaca memiliki cara cepat menolak kesetaraan yang keliru di seluruh bab.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menuliskan contoh penyangkal tanpa menghitung nilai akhir kedua rumus sehingga bukti menjadi tidak lengkap.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>E. Aturan substitusi rumus ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada prinsip penggantian sub-rumus oleh rumus lain yang ekuivalen tanpa mengubah nilai kebenaran keseluruhan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menerapkan aturan substitusi (prinsip <em>replacement</em>) untuk menyusun rumus ekuivalen baru dari hukum yang sudah diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi teorema substitusi: jika $A \equiv B$ dan $A$ merupakan sub-rumus dari $C$, maka mengganti $A$ dengan $B$ menghasilkan $C' \equiv C$</li>
    <li>Perbedaan substitusi variabel seragam dengan penggantian sub-rumus ekuivalen</li>
    <li>Langkah menjaga tanda kurung saat melakukan penggantian agar prioritas operator tidak berubah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $C[A]$ adalah rumus yang memuat kemunculan sub-rumus $A$, dan $C[B]$ adalah hasil mengganti kemunculan $A$ tersebut dengan $B$. Jika $A \equiv B$, maka $C[A] \equiv C[B]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Isolasi sub-rumus yang akan diganti beserta tanda kurung pembungkusnya.</li>
    <li>Pastikan rumus pengganti memiliki nilai kebenaran identik untuk semua valuasi.</li>
    <li>Lakukan penggantian dengan mempertahankan tanda kurung agar urutan prioritas perangkai tetap terjaga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diberikan rumus $R = p \land (q \to r)$. Karena $q \to r \equiv \neg q \lor r$, substitusi sub-rumus memberi $R \equiv p \land (\neg q \lor r)$. Jika tanda kurung dihilangkan secara ceroboh menjadi $p \land \neg q \lor r$, artinya berubah menjadi $(p \land \neg q) \lor r$ yang tidak ekuivalen.</p>
  <ul>
    <li>Substitusikan $p \to q \equiv \neg p \lor q$ ke dalam rumus $\neg(p \to q)$ dengan menjaga kurung! <strong>Kunci:</strong> $\neg(\neg p \lor q)$.</li>
    <li>Mengapa mengganti satu sub-rumus $A$ dengan $B$ tidak mengharuskan seluruh kemunculan $A$ diganti bersamaan jika $A \equiv B$? <strong>Kunci:</strong> Karena pada setiap baris tabel kebenaran nilai $A$ dan $B$ selalu sama di mana pun keduanya berada.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kaidah substitusi pada level proposisional. Substitusi kuantor pada logika predikat berada pada rumpun 02. Logika Predikat dan Inferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mekanisme kerja utama bagi seluruh manipulasi aljabar di Bab 2 hingga Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa menyertakan tanda kurung saat mengganti satu atom dengan rumus majemuk (misalnya mengganti $p$ dengan $q \lor r$ di dalam $p \land s$ menjadi $q \lor r \land s$).</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hukum identitas dan dominasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan perilaku konstanta logika Benar (T) dan Salah (F) saat dipasangkan dengan konjungsi dan disjungsi.</p>

  <details>
  <summary><h3>A. Hukum identitas: p atau Salah sama dengan p</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sifat elemen netral disjungsi (F/Salah).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menerapkan hukum identitas disjungsi $p \lor F \equiv p$ untuk menyederhanakan ekspresi logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konstanta logika $T$ (Benar/tautologi) dan $F$ (Salah/kontradiksi)</li>
    <li>Mengapa $F$ berperan sebagai elemen identitas pada operasi disjungsi ($\lor$)</li>
    <li>Verifikasi dengan dua kasus $p = B$ dan $p = S$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum identitas disjungsi menyatakan bahwa untuk setiap proposisi $p$, berlaku $p \lor F \equiv p$ (serta secara komutatif $F \lor p \equiv p$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusikan $p = B$: $B \lor S = B = p$.</li>
    <li>Substitusikan $p = S$: $S \lor S = S = p$.</li>
    <li>Gunakan hukum ini untuk menghapus suku kontradiksi yang terhubung dengan operator $\lor$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada ekspresi $(p \land q) \lor (r \land \neg r)$, karena $r \land \neg r \equiv F$, substitusi memberi $(p \land q) \lor F$. Berdasarkan hukum identitas disjungsi, hasilnya langsung sederhana menjadi $p \land q$.</p>
  <ul>
    <li>Sederhanakan rumus $(a \to b) \lor F$ menggunakan hukum identitas! <strong>Kunci:</strong> $a \to b$.</li>
    <li>Dalam pemrograman, jika kondisi tertulis `if (x > 0 || false)`, bagaimana bentuk sederhananya? <strong>Kunci:</strong> `if (x > 0)`.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas identitas disjungsi. Identitas konjungsi dibahas pada subbab B dan hukum dominasi pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengawali pasangan hukum konstanta pada Bab 2 yang esensial untuk penyederhanaan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar mengira $p \lor F \equiv F$ (itu terjadi pada konjungsi $p \land F \equiv F$).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Hukum identitas: p dan Benar sama dengan p</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sifat elemen netral konjungsi (T/Benar).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menerapkan hukum identitas konjungsi $p \land T \equiv p$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran $T$ sebagai elemen netral pada operasi konjungsi ($\land$)</li>
    <li>Verifikasi kasus $p = B$ dan $p = S$</li>
    <li>Menghilangkan tautologi yang dirangkai konjungsi pada kondisi majemuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum identitas konjungsi menyatakan bahwa untuk setiap proposisi $p$, berlaku $p \land T \equiv p$ (serta $T \land p \equiv p$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusikan $p = B$: $B \land B = B = p$.</li>
    <li>Substitusikan $p = S$: $S \land B = S = p$.</li>
    <li>Dalam penyederhanaan, setiap sub-rumus bernilai tautologi yang dihubungkan $\land$ dapat dieliminasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diberikan $(p \lor q) \land (r \lor \neg r)$. Karena $r \lor \neg r \equiv T$ (hukum negasi/tertengah dikecualikan), maka $(p \lor q) \land T \equiv p \lor q$.</p>
  <ul>
    <li>Sederhanakan $(\neg p \lor q) \land T$! <strong>Kunci:</strong> $\neg p \lor q$.</li>
    <li>Benarkah $T \land (p \land \neg q) \equiv p \land \neg q$? Sebutkan hukum yang digunakan! <strong>Kunci:</strong> Ya, hukum identitas konjungsi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas identitas konjungsi. Pengenalan hukum dominasi dilanjutkan pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan dual dari subbab A dalam himpunan hukum identitas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah mengira $p \land T \equiv T$ (yang benar $p \land T \equiv p$; sedangkan $p \lor T \equiv T$).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Hukum dominasi (anihilasi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada $p \lor T \equiv T$ dan $p \land F \equiv F$ yang menelan variabel lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengenali dan menerapkan hukum dominasi $p \lor T \equiv T$ dan $p \land F \equiv F$ untuk memangkas rumus secara drastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $T$ mendominasi operator disjungsi dan $F$ mendominasi operator konjungsi</li>
    <li>Perbedaan mendasar hukum identitas (mempertahankan $p$) dengan hukum dominasi (menghasilkan konstanta)</li>
    <li>Hubungan dengan konsep <em>short-circuit evaluation</em> dalam ilmu komputer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum dominasi (disebut juga hukum anihilasi atau null) terdiri atas dua persamaan: $$p \lor T \equiv T \qquad \text{dan} \qquad p \land F \equiv F.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah ada suku tautologi ($T$) yang dihubungkan $\lor$; seluruh disjungsi langsung bernilai $T$.</li>
    <li>Periksa apakah ada suku kontradiksi ($F$) yang dihubungkan $\land$; seluruh konjungsi langsung bernilai $F$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada ekspresi $[(p \land q) \lor (r \to s)] \land F$, betapa pun rumitnya isi kurung siku, adanya konjungsi dengan $F$ membuat keseluruhan ekspresi langsung bernilai $F$.</p>
  <ul>
    <li>Sederhanakan $[(p \lor q) \land \neg r] \lor T$! <strong>Kunci:</strong> $T$.</li>
    <li>Sederhanakan $(p \lor \neg p) \lor (q \land r)$! <strong>Kunci:</strong> $T \lor (q \land r) \equiv T$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dominasi konstanta logika. Evaluasi sirkuit logika fisik dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hukum identitas agar keempat kombinasi $(p, \text{konstanta})$ tuntas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar memasangkan konstanta sehingga menulis $p \lor F \equiv F$ atau $p \land T \equiv T$.</li>
  </ul>

  <p><strong>Sumber:</strong> Munir, R. (2016). Matematika Diskrit; Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

  <details>
  <summary><h3>D. Hukum negasi dan komplemen</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada $p \lor \neg p \equiv T$ dan $p \land \neg p \equiv F$ yang melahirkan konstanta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan hukum komplemen ($p \lor \neg p \equiv T$ dan $p \land \neg p \equiv F$) untuk memunculkan konstanta lalu menyederhanakannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum tertengah dikecualikan (<em>law of excluded middle</em>): $p \lor \neg p \equiv T$</li>
    <li>Hukum kontradiksi: $p \land \neg p \equiv F$</li>
    <li>Negasi konstanta: $\neg T \equiv F$ dan $\neg F \equiv T$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum negasi menyatakan bahwa untuk setiap proposisi $p$, berlaku $p \lor \neg p \equiv T$ dan $p \land \neg p \equiv F$, disertai $\neg T \equiv F$ dan $\neg F \equiv T$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cari pasangan suatu sub-rumus $A$ dan negasinya $\neg A$ dalam satu ekspresi.</li>
    <li>Jika dihubungkan $\lor$, ganti dengan $T$; jika dihubungkan $\land$, ganti dengan $F$.</li>
    <li>Lanjutkan penyederhanaan menggunakan hukum identitas atau dominasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \lor q) \lor \neg(p \lor q)$. Dengan memandang $A = p \lor q$, rumus berbentuk $A \lor \neg A$, yang langsung ekuivalen dengan $T$.</p>
  <ul>
    <li>Sederhanakan $(p \land q) \land \neg(p \land q)$! <strong>Kunci:</strong> $F$ (hukum kontradiksi).</li>
    <li>Sederhanakan $p \lor (\neg p \land q)$ menggunakan distributif lalu negasi! <strong>Kunci:</strong> $(p \lor \neg p) \land (p \lor q) \equiv T \land (p \lor q) \equiv p \lor q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pasangan komplemen dalam logika klasik dua nilai. Logika intuisionistik yang menolak tertengah dikecualikan berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung antara hukum identitas/dominasi dengan penyederhanaan rumus di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $p \lor \neg q \equiv T$ padahal kedua variabelnya berbeda ($p$ dan $q$).</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu identitas, dominasi, dan komplemen</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada integrasi keempat hukum konstanta dan komplemen dalam satu rangkaian penyederhanaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu merangkai hukum identitas, dominasi, dan negasi secara berurutan dengan menyebutkan nama hukum pada setiap langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi mengenali pola $(A \land \neg A)$ atau $(A \lor \neg A)$ di dalam rumus bertingkat</li>
    <li>Penulisan bukti aljabar dua kolom (ekspresi di kiri, alasan hukum di kanan)</li>
    <li>Verifikasi hasil akhir menggunakan evaluasi cepat pada satu baris nilai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti aljabar dua kolom adalah format baku yang menuliskan rumus awal, diikuti setiap langkah penyetaraan dengan tanda $\equiv$ dan keterangan nama hukum yang dipakai di sebelah kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: Terapkan hukum komplemen/negasi jika ada pasangan $A$ dan $\neg A$.</li>
    <li>Langkah 2: Terapkan hukum dominasi jika muncul $T$ dengan $\lor$ atau $F$ dengan $\land$.</li>
    <li>Langkah 3: Terapkan hukum identitas jika muncul $F$ dengan $\lor$ atau $T$ dengan $\land$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \land (q \lor \neg q)) \lor (r \land \neg r)$.<br>1. $(p \land T) \lor (r \land \neg r)$ (hukum negasi)<br>2. $(p \land T) \lor F$ (hukum negasi)<br>3. $p \lor F$ (hukum identitas konjungsi)<br>4. $p$ (hukum identitas disjungsi).</p>
  <ul>
    <li>Sederhanakan dengan bukti dua kolom: $((p \lor \neg p) \land q) \land (r \lor F)$! <strong>Kunci:</strong> $(T \land q) \land r \equiv q \land r$.</li>
    <li>Sederhanakan: $(p \lor q) \land (F \lor (r \land \neg r))$! <strong>Kunci:</strong> $(p \lor q) \land (F \lor F) \equiv (p \lor q) \land F \equiv F$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan pada subbab ini dibatasi pada hukum Bab 2. Hukum idempoten, komutatif, asosiatif, dan distributif dibahas pada Bab 3-7.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan format penulisan bukti yang konsisten untuk seluruh bab selanjutnya.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melompati beberapa langkah sekaligus tanpa menuliskan nama hukum yang membenarkan transisi.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hukum idempoten</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa pengulangan proposisi yang sama dengan disjungsi atau konjungsi dapat diringkas menjadi satu kemunculan.</p>

  <details>
  <summary><h3>A. Hukum idempoten disjungsi: p atau p sama dengan p</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada reduksi pengulangan $p \lor p \equiv p$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menggunakan hukum idempoten disjungsi untuk menghapus suku kembar pada ekspresi disjungsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna istilah <em>idempoten</em> (operasi yang memberi hasil sama ketika diterapkan pada dirinya sendiri)</li>
    <li>Pembuktian $p \lor p \equiv p$ dengan nilai $B$ dan $S$</li>
    <li>Berlakunya hukum idempoten untuk sub-rumus majemuk: $A \lor A \equiv A$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum idempoten disjungsi menyatakan bahwa untuk setiap rumus proposisional $p$, berlaku $p \lor p \equiv p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah dua suku yang dihubungkan $\lor$ benar-benar identik (atau telah dibuktikan ekuivalen).</li>
    <li>Gabungkan kedua suku kembar menjadi satu suku tunggal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diberikan syarat 'nilai matematika di atas $80$ atau nilai matematika di atas $80$'. Secara logis, ini adalah $p \lor p$ yang berdasarkan hukum idempoten langsung diringkas menjadi $p$ ('nilai matematika di atas $80$').</p>
  <ul>
    <li>Sederhanakan $(p \land q) \lor (p \land q)$! <strong>Kunci:</strong> $p \land q$.</li>
    <li>Apakah hukum idempoten berlaku pada penjumlahan bilangan real biasa ($x + x = x$)? Bandingkan dengan logika! <strong>Kunci:</strong> Tidak, pada bilangan real hanya benar untuk $x = 0$, sedangkan dalam logika $p \lor p \equiv p$ berlaku untuk semua proposisi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas idempoten pada disjungsi. Kasus konjungsi dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sifat khas aljabar Boolean/logika yang membedakannya dari aritmetika biasa.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $p \lor p$ menjadi $2p$ seperti pada aljabar bilangan real.</li>
  </ul>

  <p><strong>Sumber:</strong> Boole, G. (1854). An Investigation of the Laws of Thought; Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Hukum idempoten konjungsi: p dan p sama dengan p</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada reduksi pengulangan $p \land p \equiv p$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menggunakan hukum idempoten konjungsi untuk menghapus syarat ganda yang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian $p \land p \equiv p$ untuk $p = B$ dan $p = S$</li>
    <li>Aplikasi pada pemangkasan syarat berulang dalam aturan bisnis dan kondisi program</li>
    <li>Generalisasi ke $n$ kemunculan berulang: $p \land p \land \dots \land p \equiv p$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum idempoten konjungsi menyatakan bahwa untuk setiap rumus proposisional $p$, berlaku $p \land p \equiv p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi kemunculan ganda dari rumus yang sama dalam satu rangkaian konjungsi.</li>
    <li>Sederhanakan menjadi satu kemunculan tanpa mengubah nilai kebenaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dalam ekspresi $(\neg p \lor q) \land (\neg p \lor q) \land r$, dua faktor pertama identik sehingga hukum idempoten meringkasnya menjadi $(\neg p \lor q) \land r$.</p>
  <ul>
    <li>Sederhanakan $(p \to q) \land (p \to q)$! <strong>Kunci:</strong> $p \to q$.</li>
    <li>Buktikan $p \land p \equiv p$ dengan dua kasus nilai kebenaran! <strong>Kunci:</strong> Jika $p = B$, $B \land B = B = p$; jika $p = S$, $S \land S = S = p$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas idempoten pada konjungsi. Operator implikasi dan biimplikasi tidak idempoten sehingga berada di luar subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A sebagai pasangan dual hukum idempoten.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $p \land p \equiv p^2$ seperti perkalian bilangan atau mengira $p \to p$ setara dengan $p$ (padahal $p \to p \equiv T$).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Idempoten pada rumus majemuk</h3></summary>

  <p><strong>Catatan:</strong> Fokus mengenali kesamaan bentuk setelah penataan ulang atau penyetaraan sub-rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggabungkan hukum idempoten dengan hukum lain untuk menyederhanakan sub-rumus majemuk yang tampak berbeda namun ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji kesamaan struktural dua sub-rumus yang disusun ulang</li>
    <li>Contoh gabungan idempoten dengan hukum identitas</li>
    <li>Pengenalan kasus non-idempoten pada operator $\oplus$ (XOR): $p \oplus p \equiv F$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang rumus majemuk $A$ dan $B$ dengan $A \equiv B$, berlaku $A \lor B \equiv A$ dan $A \land B \equiv A$ melalui substitusi lalu idempoten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sederhanakan tiap bagian rumus terlebih dahulu hingga bentuknya seragam.</li>
    <li>Terapkan idempoten jika kedua bagian menjadi identik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \land q) \lor (q \land p)$. Dengan hukum komutatif, $(q \land p) \equiv (p \land q)$, sehingga ekspresi menjadi $(p \land q) \lor (p \land q) \equiv p \land q$ oleh hukum idempoten.</p>
  <ul>
    <li>Sederhanakan $(p \to q) \land (\neg p \lor q)$! <strong>Kunci:</strong> $(\neg p \lor q) \land (\neg p \lor q) \equiv \neg p \lor q$.</li>
    <li>Apakah operator eksklusif XOR ($\oplus$) bersifat idempoten? Berikan hasilnya! <strong>Kunci:</strong> Tidak, karena $p \oplus p \equiv F$, bukan $p$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas penerapan idempoten pada sub-rumus proposisional. Operator XOR mendalam berada di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan hukum idempoten dengan hukum substitusi Bab 1 dan hukum komutatif Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung membuang salah satu dari $p \oplus p$ menjadi $p$ (salah; seharusnya $F$).</li>
  </ul>

  <p><strong>Sumber:</strong> Munir, R. (2016). Matematika Diskrit; Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>D. Menghapus syarat duplikat dalam basis data dan aturan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada contoh terapan nyata eliminasi syarat redundan dengan hukum idempoten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memodelkan syarat filter redundan pada kueri atau aturan administrasi dan memangkasnya menggunakan hukum idempoten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi klausul redundan dalam ekspresi `WHERE` SQL atau percabangan `if`</li>
    <li>Mengapa penggabungan dua aturan dari tim berbeda sering menghasilkan duplikasi syarat</li>
    <li>Manfaat keterbacaan dan pemeliharaan setelah eliminasi syarat kembar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu filter majemuk $C_1 \land C_2 \land C_1$ setara secara logis dengan $C_1 \land C_2$, sehingga evaluasi kondisi kembar dapat dihapus tanpa mengubah himpunan data yang lolos seleksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pecah aturan majemuk menjadi proposisi atomik $p, q, r$.</li>
    <li>Kelompokkan proposisi yang sama.</li>
    <li>Terapkan hukum idempoten untuk membuang pengulangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sebuah aturan beasiswa berbunyi: 'Pelamar diterima jika (IPK $\ge 3{,}5$ dan aktif organisasi) dan (aktif organisasi).' Dengan $p$: IPK $\ge 3{,}5$ dan $q$: aktif organisasi, aturan berbentuk $(p \land q) \land q \equiv p \land (q \land q) \equiv p \land q$ (cukup sekali menyebut aktif organisasi).</p>
  <ul>
    <li>Terjemahkan dan sederhanakan aturan `lulus = (nilai >= 70) || (hadir >= 80) || (nilai >= 70)`! <strong>Kunci:</strong> `lulus = (nilai >= 70) || (hadir >= 80)`.</li>
    <li>Sederhanakan aturan keamanan `(kartu_valid AND pin_benar) AND (kartu_valid AND biometrik_cocok)`! <strong>Kunci:</strong> `kartu_valid AND pin_benar AND biometrik_cocok`.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aspek logika proposisional murni dari filter aturan, bukan optimasi indeks atau rencana eksekusi mesin basis data.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori idempoten dengan kasus praktis penyederhanaan aturan di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus syarat yang mirip padahal berbeda batas angkanya (misalnya mengira $x \ge 70$ sama dengan $x > 70$).</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science: Modelling and Reasoning about Systems (2nd ed.).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan pembuktian idempoten dan catatan langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada disiplin pencatatan alasan idempoten bersama hukum identitas dan dominasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memverifikasi dan mencatat penggunaan hukum idempoten dalam bukti multi-langkah tanpa mencampuradukkannya dengan hukum absorpsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan jelas antara idempoten ($p \lor p \equiv p$) dan absorpsi ($p \lor (p \land q) \equiv p$)</li>
    <li>Uji nilai kebenaran pada ekspresi sebelum dan sesudah reduksi</li>
    <li>Pendokumentasian alasan hukum pada setiap baris pembuktian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum idempoten hanya menggabungkan dua suku yang identik, sedangkan hukum absorpsi (Bab 10) menghilangkan suku yang memuat variabel tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis langkah perubahan satu hukum per baris.</li>
    <li>Cantumkan keterangan 'Hukum Idempoten' tepat di samping baris reduksi suku kembar.</li>
    <li>Cocokkan minimal satu baris $p=B$ dan $p=S$ untuk memastikan nilai tak berubah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \lor F) \lor (p \land T)$.<br>1. $p \lor (p \land T)$ (hukum identitas disjungsi)<br>2. $p \lor p$ (hukum identitas konjungsi)<br>3. $p$ (hukum idempoten disjungsi).</p>
  <ul>
    <li>Sederhanakan dengan mencatat hukum tiap langkah: $(p \land T) \land (p \lor F)$! <strong>Kunci:</strong> $p \land (p \lor F)$ (identitas konjungsi) $\equiv p \land p$ (identitas disjungsi) $\equiv p$ (idempoten konjungsi).</li>
    <li>Sederhanakan: $(a \land b) \lor (a \land b) \lor F$! <strong>Kunci:</strong> $(a \land b) \lor F$ (idempoten) $\equiv a \land b$ (identitas).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan di sini menutup Bab 3. Pengoperasian negasi bertumpuk dibahas pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keteraturan pencatatan bukti aljabar yang terus digunakan pada Bab 4-13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyebut reduksi $p \lor (p \land q) \equiv p$ sebagai hukum idempoten padahal itu hukum absorpsi.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Hukum negasi ganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sifat involusi negasi bahwa menegasikan suatu proposisi dua kali mengembalikan nilai kebenaran asalnya.</p>

  <details>
  <summary><h3>A. Bukan bukan p sama dengan p</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian dan makna involusi $\neg(\neg p) \equiv p$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan hukum negasi ganda (involusi) $\neg(\neg p) \equiv p$ dan menerapkannya pada proposisi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti istilah <em>involusi</em> (operasi yang menjadi invers bagi dirinya sendiri)</li>
    <li>Pembuktian melalui dua kasus nilai kebenaran $p = B$ dan $p = S$</li>
    <li>Analogi sakelar pembalik keadaan (<em>toggle</em>) yang ditekan dua kali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum negasi ganda (hukum involusi) menyatakan bahwa untuk setiap proposisi $p$ dalam logika klasik dua nilai, berlaku $\neg(\neg p) \equiv p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika terdapat dua tanda negasi berurutan $\neg\neg A$, hapus keduanya secara berpasangan.</li>
    <li>Untuk $k$ tanda negasi berurutan $\neg^k A$: jika $k$ genap hasilnya $A$, jika $k$ ganjil hasilnya $\neg A$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $p = B$, maka $\neg p = S$ dan $\neg(\neg p) = \neg S = B = p$. Untuk $p = S$, maka $\neg p = B$ dan $\neg(\neg p) = \neg B = S = p$. Karena itu, $\neg\neg\neg\neg p \equiv p$, sedangkan $\neg\neg\neg p \equiv \neg p$.</p>
  <ul>
    <li>Sederhanakan $\neg(\neg(\neg p))$! <strong>Kunci:</strong> $\neg p$ (3 tanda negasi, ganjil).</li>
    <li>Sederhanakan $\neg(\neg(p \land q))$! <strong>Kunci:</strong> $p \land q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hukum negasi ganda berlaku penuh dalam logika klasik dua nilai. Penolakannya dalam logika intuisionistik berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat mutlak saat membalik tanda dalam Hukum De Morgan (Bab 8-9) dan bukti kontraposisi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus tanda negasi hanya satu buah atau keliru mengira $\neg(\neg p) \equiv \neg p$.</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>B. Negasi ganda dalam kalimat bahasa Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Fokus mengenali dan membersihkan kalimat negatif ganda yang rancu atau berbelit dalam teks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyederhanakan kalimat berbahasa Indonesia yang memuat dua kata ingkar agar maknanya lebih jernih dan tepat secara logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola negasi ganda dalam bahasa alami: 'tidak benar bahwa tidak ...', 'bukan tidak mungkin'</li>
    <li>Perbedaan negasi ganda logis dengan penekanan stilistika yang ambigu dalam percakapan</li>
    <li>Mengubah kalimat berbelit menjadi pernyataan positif yang setara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika formal, ungkapan 'tidak benar bahwa ($x$ tidak memiliki sifat $P$)' diterjemahkan sebagai $\neg(\neg P(x))$ yang secara logis ekuivalen dengan '$x$ memiliki sifat $P$' ($P(x)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi proposisi positif inti $p$ di dalam kalimat.</li>
    <li>Hitung lapisan kata ingkar (bukan, tidak, gagal, tanpa) yang bekerja pada $p$.</li>
    <li>Sederhanakan pasangan kata ingkar ganda menjadi bentuk positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kalimat 'Tidak benar bahwa proyek tersebut tidak lulus uji' memiliki inti $p$: 'proyek tersebut lulus uji'. Bentuk logisnya $\neg(\neg p) \equiv p$, sehingga kalimat ringkas yang ekuivalen adalah 'Proyek tersebut lulus uji'.</p>
  <ul>
    <li>Sederhanakan kalimat logis berikut ke bentuk positif: 'Bukan tidak mungkin bahwa ia tidak hadir'? (Hati-hati dengan jumlah ingkar!) <strong>Kunci:</strong> 3 ingkar ('bukan', 'tidak', 'tidak') = $\neg\neg\neg p \equiv \neg p$, yaitu 'Mungkin ia tidak hadir' (atau 'Tidak mungkin ia hadir' bergantung cakupan 'mungkin').</li>
    <li>Sederhanakan: 'Tidak benar bahwa tidak ada siswa yang terlambat' (dalam logika kalimat 'bukan tidak ada'). <strong>Kunci:</strong> Ada siswa yang terlambat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas penyederhanaan negasi ganda proposisional. Analisis nuansa pragmatik linguistik berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menghindari jebakan kalimat berlapis pada soal cerita Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan perbedaan antara penegas gaya bahasa sehari-hari dengan negasi logis formal pada kontrak atau aturan tertulis.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.). New York: Routledge.</p>

  </details>

  <details>
  <summary><h3>C. Negasi ganda bersama tanda kurung</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kehati-hatian membedakan $\neg(\neg p \land q)$ dari $\neg\neg p \land q$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan tanda negasi yang langsung menempel pada satu atom dengan tanda negasi yang memayungi seluruh tanda kurung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas operator: negasi ($\neg$) lebih kuat daripada konjungsi ($\land$) dan disjungsi ($\lor$)</li>
    <li>Mengapa $\neg(\neg p \land q)$ tidak boleh langsung dicoret tanda negasinya menjadi $p \land q$</li>
    <li>Langkah wajib menerapkan De Morgan dulu sebelum negasi ganda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rumus $\neg\neg p \land q$, kedua negasi bekerja langsung pada $p$ sehingga $\neg\neg p \land q \equiv p \land q$. Sebaliknya, pada $\neg(\neg p \land q)$, negasi luar bekerja pada seluruh konjungsi, sehingga tidak langsung membatalkan negasi di dalam kurung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah kedua tanda $\neg$ mengapit tepat objek yang sama.</li>
    <li>Jika di antara keduanya ada tanda kurung dengan operator biner ($\land$ atau $\lor$), selesaikan kurung dengan Hukum De Morgan terlebih dahulu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bandingkan $(\neg\neg p) \land q \equiv p \land q$ dengan $\neg(\neg p \land q)$. Jika diuji pada $p = B, q = S$: $(\neg\neg p) \land q = B \land S = S$, sedangkan $\neg(\neg p \land q) = \neg(S \land S) = \neg S = B$. Keduanya jelas tidak ekuivalen.</p>
  <ul>
    <li>Buktikan dengan satu contoh penyangkal bahwa $\neg(\neg p \lor q) \not\equiv p \lor q$! <strong>Kunci:</strong> Untuk $p = B, q = B$: ruas kiri $\neg(S \lor B) = S$, sedangkan ruas kanan $B \lor B = B$.</li>
    <li>Pada rumus $\neg(\neg(p \lor q))$, bolehkah kedua negasi langsung dicoret? Jelaskan! <strong>Kunci:</strong> Ya, karena negasi luar memayungi langsung negasi dalam dari objek yang persis sama $(p \lor q)$, hasilnya $p \lor q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh Hukum De Morgan pada kurung dibahas di Bab 8 dan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan langsung agar pembaca tidak salah mencoret negasi saat mengerjakan Bab 8, 9, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencoret tanda negasi luar dengan tanda negasi milik satu variabel saja di dalam kurung.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>D. Kegunaan negasi ganda dalam penyederhanaan dan bukti</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada peran negasi ganda saat menyederhanakan hasil De Morgan dan membuktikan kontraposisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan hukum negasi ganda sebagai langkah pembersihan setelah penerapan Hukum De Morgan atau pengubahan implikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan hasil negasi dari implikasi: $\neg(p \to q) \equiv \neg(\neg p \lor q) \equiv \neg\neg p \land \neg q \equiv p \land \neg q$</li>
    <li>Mengubah $p$ menjadi $\neg\neg p$ secara sengaja untuk memicu bentuk De Morgan atau dualitas</li>
    <li>Peran dalam pembuktian tidak langsung (bukti dengan kontradiksi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan hukum negasi ganda dua arah, setiap proposisi $p$ dapat ditulis ulang sebagai $\neg\neg p$ apabila dibutuhkan untuk mencocokkan pola transformasi aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Arah kanan-ke-kiri ($
eg
eg A 	o A$): untuk menghapus negasi ganda.</li>
    <li>Arah kiri-ke-kanan ($A 	o 
eg
eg A$): untuk memunculkan negasi agar dapat difaktorkan oleh De Morgan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ubah disjungsi $p \lor q$ ke bentuk yang hanya memakai $\neg$ dan $\land$: mulai dari $p \lor q \equiv \neg\neg p \lor \neg\neg q$ (negasi ganda), lalu tarik negasi ke luar (De Morgan, Bab 9) menjadi $\neg(\neg p \land \neg q)$.</p>
  <ul>
    <li>Sederhanakan $\neg(\neg p \lor \neg q)$ menggunakan De Morgan lalu negasi ganda! <strong>Kunci:</strong> $\neg\neg p \land \neg\neg q \equiv p \land q$.</li>
    <li>Tunjukkan cara mengubah $p \land q$ menjadi bentuk yang hanya memakai $\neg$ dan $\lor$! <strong>Kunci:</strong> $p \land q \equiv \neg\neg(p \land q) \equiv \neg(\neg p \lor \neg q)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan reduksi perangkai secara menyeluruh menjadi pokok bahasan Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan negasi ganda dengan teknik eliminasi perangkai dan Hukum De Morgan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap hukum negasi ganda hanya boleh dipakai untuk menghapus tanda $\neg$, padahal dalam pembuktian sering dibutuhkan arah sebaliknya ($p \equiv \neg\neg p$).</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science; Enderton, H. B. (2001). A Mathematical Introduction to Logic.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi negasi ganda dalam rantai aljabar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemeriksaan konsistensi jumlah tanda negasi dalam rantai penyetaraan panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengaudit langkah-langkah penyederhanaan yang memuat banyak tanda negasi menggunakan paritas negasi dan substitusi nilai uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit cepat penghapusan pasangan negasi di tiap sub-rumus</li>
    <li>Pemeriksaan konsistensi nilai pada $(p, q) = (B, S)$ dan $(S, B)$</li>
    <li>Latihan campuran negasi ganda dengan identitas, dominasi, dan idempoten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paritas tanda negasi yang langsung bertumpuk pada satu ekspresi $A$ harus tetap sama sebelum dan sesudah penerapan hukum negasi ganda: genap tetap genap ($A$), ganjil tetap ganjil ($\neg A$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tandai semua pasangan $\neg\neg$ yang memayungi objek identik.</li>
    <li>Hapus setiap pasangan secara bertahap satu per satu.</li>
    <li>Uji hasil akhir terhadap ekspresi awal dengan satu valuasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $\neg\neg(p \lor F) \land \neg\neg(\neg\neg q)$. Langkah 1: $(p \lor F) \land (\neg\neg q)$ (negasi ganda). Langkah 2: $p \land q$ (identitas disjungsi & negasi ganda).</p>
  <ul>
    <li>Sederhanakan: $\neg\neg(\neg T \lor p)$! <strong>Kunci:</strong> $\neg T \lor p \equiv F \lor p \equiv p$.</li>
    <li>Sederhanakan: $\neg\neg(p \land p) \lor \neg\neg F$! <strong>Kunci:</strong> $(p \land p) \lor F \equiv p \lor F \equiv p$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 4. Pertukaran urutan dua proposisi dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran pembaca dalam menangani negasi bertingkat di Bab 8-13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus tanda $\neg$ secara acak tanpa mengelompokkannya menjadi pasangan.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Hukum komutatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sifat pertukaran urutan operan pada konjungsi dan disjungsi beserta batasnya terhadap operator non-komutatif.</p>

  <details>
  <summary><h3>A. Urutan tidak berpengaruh pada konjungsi dan disjungsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada konsep umum komutativitas $A \star B \equiv B \star A$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan makna hukum komutatif dalam logika proposisional dan membedakannya dari operator yang peka urutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi umum sifat komutatif suatu operasi biner</li>
    <li>Hukum komutatif logika: $p \land q \equiv q \land p$ dan $p \lor q \equiv q \lor p$</li>
    <li>Daftar perangkai yang komutatif ($\land, \lor, \leftrightarrow, \oplus$) vs tidak komutatif ($\to$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum komutatif menyatakan bahwa untuk setiap proposisi $p$ dan $q$, berlaku $$p \land q \equiv q \land p \qquad \text{dan} \qquad p \lor q \equiv q \lor p.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji apakah operator utamanya adalah $\land$ atau $\lor$ (atau $\leftrightarrow, \oplus$).</li>
    <li>Jika ya, posisi kedua operan boleh ditukar tanpa mengubah nilai kebenaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pernyataan '$p$ dan $q$' ekuivalen dengan '$q$ dan $p$'. Sebaliknya, pada implikasi 'jika $p$ maka $q$' ($p \to q$), urutan tidak boleh ditukar menjadi $q \to p$ (konvers) karena nilainya berbeda saat $p = B, q = S$.</p>
  <ul>
    <li>Manakah di antara operator berikut yang bersifat komutatif: $\land$, $\lor$, $\to$, $\leftrightarrow$? <strong>Kunci:</strong> $\land$, $\lor$, dan $\leftrightarrow$ (operator $\to$ tidak komutatif).</li>
    <li>Mengapa $p \land q$ selalu bernilai sama dengan $q \land p$ dalam tabel kebenaran? <strong>Kunci:</strong> Karena keduanya hanya bernilai $B$ saat $p$ dan $q$ sama-sama $B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sifat komutatif secara konseptual. Contoh khusus konjungsi dan disjungsi diperdalam pada subbab B dan C.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 5 dan menyiapkan teknik penataan ulang suku sebelum hukum asosiatif (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menukar posisi premis dan konklusi pada implikasi $p \to q$ sambil mengira hukum komutatif berlaku.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan komutatif pada konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penataan ulang faktor konjungsi untuk memunculkan pasangan komplemen atau idempoten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan hukum komutatif konjungsi untuk mendekatkan variabel yang sama atau saling berlawanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penataan ulang pasangan faktor konjungsi agar rapi dan terurut alfabetis</li>
    <li>Menggabungkan komutatif dengan idempoten ($q \land p \land q \equiv p \land q$) dan komplemen ($p \land q \land \neg p \equiv F$)</li>
    <li>Perbedaan urutan logika dengan urutan kronologis dalam bahasa sehari-hari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui komutatif konjungsi, ekspresi $q \land p$ dapat diganti menjadi $p \land q$ agar seragam secara leksikografis atau untuk memudahkan identifikasi pasangan $p \land \neg p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi faktor konjungsi yang memuat variabel sama.</li>
    <li>Tukar urutan dengan hukum komutatif sehingga keduanya berdampingan.</li>
    <li>Sederhanakan dengan hukum idempoten atau komplemen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $p \land (q \land \neg p)$. Dengan komutatif pada kurung dalam diperoleh $p \land (\neg p \land q)$, lalu (memakai asosiatif Bab 6) menjadi $(p \land \neg p) \land q \equiv F \land q \equiv F$.</p>
  <ul>
    <li>Ubah urutan huruf agar alfabetis dan sederhanakan: $r \land p \land r$! <strong>Kunci:</strong> $p \land (r \land r) \equiv p \land r$.</li>
    <li>Dalam kalimat 'Ia membuka pintu dan masuk ruangan', mengapa secara logika murni $p \land q \equiv q \land p$ meskipun secara kronologis terdengar aneh? <strong>Kunci:</strong> Karena logika proposisional klasik hanya menilai nilai kebenaran kedua kejadian tanpa memodelkan urutan waktu.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan di sini berfokus pada konjungsi logika murni, bukan logika temporal.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan alasan praktis mengapa komutatif dibutuhkan dalam rantai penyederhanaan aljabar.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan dua pernyataan konjungsi yang urutannya berbeda tidak mungkin ekuivalen hanya karena nuansa waktu dalam kalimat cerita.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Penerapan komutatif pada disjungsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penataan ulang suku disjungsi untuk memunculkan pola penyederhanaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menerapkan hukum komutatif disjungsi untuk merapikan urutan suku dan memicu hukum idempoten atau komplemen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penataan ulang suku disjungsi: $q \lor p \equiv p \lor q$</li>
    <li>Penerapan pada kalimat majemuk 'atau'</li>
    <li>Persiapan pengurutan literal dalam bentuk normal disjungtif (Buku 07)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan komutatif disjungsi, suku $q \lor p$ selalu dapat ditulis ulang sebagai $p \lor q$ tanpa mengubah himpunan valuasi benarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah seluruh operator penghubung adalah $\lor$.</li>
    <li>Tukar posisi suku agar variabel yang sama atau pasangan $(p, \neg p)$ berdekatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada ekspresi $(q \lor p) \lor (p \lor q)$, komutatif disjungsi pada suku pertama menghasilkan $(p \lor q) \lor (p \lor q)$, yang langsung disederhanakan oleh idempoten menjadi $p \lor q$.</p>
  <ul>
    <li>Sederhanakan: $(\neg q \lor p) \lor (p \lor \neg q)$! <strong>Kunci:</strong> $p \lor \neg q$.</li>
    <li>Tukar urutan agar bentuk standar alfabetis: $(r \lor \neg p) \lor q$! <strong>Kunci:</strong> $\neg p \lor q \lor r$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penataan ulang suku disjungsi sederhana. Pembentukan DNF/CNF kanonik merupakan pokok Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab B sebagai pasangan dual hukum komutatif.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menukar bagian dalam dan luar tanda kurung ketika operatornya berbeda, misalnya mengira $(p \lor q) \land r \equiv p \lor (q \land r)$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Batas komutatif: operator implikasi tidak komutatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian bahwa $p \to q$ tidak sama dengan $q \to p$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan perangkai yang komutatif dari implikasi ($\to$) beserta cara aman menukar posisi pada implikasi (kontraposisi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh penyangkal $p \to q \not\equiv q \to p$</li>
    <li>Bentuk yang benar saat menukar posisi pada implikasi adalah kontraposisi: $p \to q \equiv \neg q \to \neg p$</li>
    <li>Peringatan pada kasus <em>short-circuit</em> pemrograman yang memiliki efek samping</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi tidak komutatif: $p \to q \not\equiv q \to p$. Penukaran yang sah wajib menegasikan kedua sisi sekaligus: $p \to q \equiv \neg q \to \neg p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jangan pernah menukar $p$ dan $q$ langsung di sekitar panah $\to$.</li>
    <li>Jika ingin membalik arah implikasi, negasikan kedua ruas menjadi $\neg q \to \neg p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Misalkan $p$: 'hari hujan' dan $q$: 'halaman basah'. Pernyataan $p \to q$ ('jika hujan maka halaman basah') tidak ekuivalen dengan $q \to p$ ('jika halaman basah maka hujan', sebab bisa saja karena disiram). Bentuk yang benar-benar ekuivalen adalah $\neg q \to \neg p$ ('jika halaman tidak basah maka tidak hujan').</p>
  <ul>
    <li>Berikan valuasi penyangkal bahwa $p \to q \not\equiv q \to p$! <strong>Kunci:</strong> $p = S, q = B$: $S \to B = B$, sedangkan $B \to S = S$.</li>
    <li>Tuliskan bentuk ekuivalen yang benar dari $a \to \neg b$ jika posisi $a$ dan $b$ dibalik! <strong>Kunci:</strong> $b \to \neg a$ (kontraposisi: $\neg(\neg b) \to \neg a \equiv b \to \neg a$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci mengenai konvers, invers, dan kontraposisi dibahas pada Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antara hukum komutatif (Bab 5) dan kesalahan pembalikan implikasi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $p \to q \equiv q \to p$ karena menganggap 'jika-maka' simetris seperti 'jika dan hanya jika'.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>E. Komutatif dalam bukti aljabar bertahap</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pencatatan transisi komutatif yang eksplisit dan tidak melompati langkah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyisipkan langkah komutatif dengan jelas dalam bukti dua kolom untuk merapikan rumus hasil transformasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan alasan 'Hukum Komutatif' secara presisi di baris yang bertukar posisi</li>
    <li>Kombinasi komutatif dengan hukum identitas ($F \lor p \equiv p \lor F \equiv p$)</li>
    <li>Uji konsistensi rumus sebelum dan sesudah pertukaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bukti formal, penulisan $T \land p \equiv p$ sebenarnya melalui langkah komutatif $T \land p \equiv p \land T$ diikuti hukum identitas $p \land T \equiv p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek apakah urutan saat ini sudah cocok dengan bentuk kiri hukum yang ingin dipakai.</li>
    <li>Jika belum, lakukan komutatif satu baris dulu, baru terapkan hukum selanjutnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $F \lor (q \land p)$.<br>1. $(q \land p) \lor F$ (hukum komutatif disjungsi)<br>2. $(p \land q) \lor F$ (hukum komutatif konjungsi)<br>3. $p \land q$ (hukum identitas disjungsi).</p>
  <ul>
    <li>Sederhanakan dengan langkah eksplisit: $T \land (r \lor p)$! <strong>Kunci:</strong> $(r \lor p) \land T$ (komutatif) $\equiv r \lor p$ (identitas) $\equiv p \lor r$ (komutatif).</li>
    <li>Ubah $(\neg q \land p) \lor F$ menjadi urutan alfabetis tersederhana! <strong>Kunci:</strong> $(p \land \neg q) \lor F \equiv p \land \neg q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 5. Pengelompokan tanda kurung tiga proposisi dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung ke hukum asosiatif pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis dua atau tiga perubahan urutan sekaligus di baris yang berbeda tanpa keterangan hukum yang memadai.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Hukum asosiatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kebebasan pengelompokan tanda kurung pada rangkaian tiga atau lebih proposisi dengan operator yang sama.</p>

  <details>
  <summary><h3>A. Pengelompokan tidak berpengaruh pada operator sejenis</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hukum $(p \land q) \land r \equiv p \land (q \land r)$ dan $(p \lor q) \lor r \equiv p \lor (q \lor r)$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menjelaskan bahwa letak tanda kurung tidak mengubah nilai kebenaran pada rangkaian operator sejenis ($\land$ semua atau $\lor$ semua).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi hukum asosiatif konjungsi dan disjungsi</li>
    <li>Mengapa urutan huruf $(p, q, r)$ tetap sama pada hukum asosiatif (berbeda dari komutatif)</li>
    <li>Alasan tanda kurung boleh dihilangkan pada ekspresi murni $p \land q \land r$ atau $p \lor q \lor r$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum asosiatif menyatakan bahwa untuk setiap proposisi $p, q, r$: $$(p \land q) \land r \equiv p \land (q \land r) \qquad \text{dan} \qquad (p \lor q) \lor r \equiv p \lor (q \lor r).$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah seluruh operator penghubung dalam rangkaian adalah sama ($\land$ semua atau $\lor$ semua).</li>
    <li>Jika sama, tanda kurung dapat digeser atau dihapus seluruhnya tanpa mengubah nilai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $p \land q \land r$, baik $(p \land q) \land r$ maupun $p \land (q \land r)$ bernilai $B$ hanya pada satu kasus tunggal, yaitu saat ketiganya bernilai $B$. Demikian pula $(p \lor q) \lor r$ dan $p \lor (q \lor r)$ bernilai $S$ hanya saat ketiganya bernilai $S$.</p>
  <ul>
    <li>Manakah yang benar tanpa mengubah urutan huruf: mengubah $(p \lor q) \lor r$ menjadi $p \lor (q \lor r)$ disebut hukum apa? <strong>Kunci:</strong> Hukum asosiatif disjungsi.</li>
    <li>Jika seluruh 8 baris $(p, q, r)$ diperiksa, pada berapa baris $(p \lor q) \lor r$ bernilai $B$? <strong>Kunci:</strong> $7$ baris (hanya bernilai $S$ saat $p = S, q = S, r = S$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas asosiatif untuk operator sejenis. Campuran $\land$ dan $\lor$ tidak asosiatif dan wajib memakai hukum distributif (Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hukum komutatif (Bab 5) sehingga rangkaian atom dapat disusun ulang dengan bebas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus tanda kurung pada rumus campuran seperti $(p \lor q) \land r$ seolah-olah bersifat asosiatif.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Contoh pengelompokan tiga atom</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan ekspresi tiga variabel dengan menggeser tanda kurung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggeser tanda kurung pada ekspresi tiga variabel agar pasangan komplemen, identitas, atau idempoten terisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengelompokkan $(p \land \neg p)$ dari $p \land (\neg p \land q)$</li>
    <li>Mengelompokkan $(q \lor q)$ dari $(p \lor q) \lor q$</li>
    <li>Perbandingan efisiensi antara mengecek tabel 8 baris vs 2 baris aljabar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran tanda kurung memungkinkan sub-rumus berdekatan disederhanakan terlebih dahulu menggunakan hukum Bab 2 atau Bab 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Amati variabel mana yang muncul dua kali (langsung atau sebagai negasi).</li>
    <li>Geser kurung menggunakan hukum asosiatif untuk mengurung kedua variabel tersebut bersama.</li>
    <li>Sederhanakan isi kurung baru.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \lor q) \lor \neg q$. Dengan hukum asosiatif diperoleh $p \lor (q \lor \neg q)$. Berdasarkan hukum negasi, $q \lor \neg q \equiv T$, sehingga menjadi $p \lor T \equiv T$ (hukum dominasi).</p>
  <ul>
    <li>Sederhanakan $(p \land q) \land \neg q$! <strong>Kunci:</strong> $p \land (q \land \neg q) \equiv p \land F \equiv F$.</li>
    <li>Sederhanakan $(a \lor b) \lor b$! <strong>Kunci:</strong> $a \lor (b \lor b) \equiv a \lor b$ (asosiatif lalu idempoten).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tiga atom dengan operator sejenis. Penyebaran dua operator berbeda dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat nyata asosiatif dalam memicu hukum Bab 2 dan Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung membatalkan $q$ dan $\neg q$ padahal terhubung dengan operator berbeda (misalnya $(p \lor q) \land \neg q \not\equiv p \lor F$).</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Menguji kasus non-asosiatif (operator campuran dan implikasi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus membuktikan bahwa implikasi dan operator campuran tidak memenuhi sifat asosiatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dengan contoh penyangkal bahwa $(p \lor q) \land r \not\equiv p \lor (q \land r)$ dan $(p \to q) \to r \not\equiv p \to (q \to r)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti penyangkal ketak-asosiatifan operator campuran $\lor$ dan $\land$</li>
    <li>Bukti penyangkal ketak-asosiatifan operator implikasi $\to$</li>
    <li>Perbedaan notasi $(p \to q) \to r$ dengan $p \to (q \to r)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua operator berbeda digabungkan, seperti $\lor$ dan $\land$, penggeseran tanda kurung mengubah nilai kebenaran rumus sehingga $(p \lor q) \land r \not\equiv p \lor (q \land r)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih nilai $p = B, q = S, r = S$ untuk menguji operator campuran.</li>
    <li>Hitung nilai ruas kiri dan ruas kanan secara terpisah untuk menunjukkan ketidakcocokan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Uji $(p \lor q) \land r$ vs $p \lor (q \land r)$ pada $p = B, q = S, r = S$. Ruas kiri: $(B \lor S) \land S = B \land S = S$. Ruas kanan: $B \lor (S \land S) = B \lor S = B$. Karena $S \neq B$, keduanya tidak ekuivalen.</p>
  <ul>
    <li>Berikan satu valuasi penyangkal bahwa $(p \land q) \lor r \not\equiv p \land (q \lor r)$! <strong>Kunci:</strong> Untuk $p = S, q = S, r = B$: ruas kiri $S \lor B = B$, ruas kanan $S \land B = S$.</li>
    <li>Hitung nilai $(p \to q) \to r$ dan $p \to (q \to r)$ untuk $p = S, q = B, r = S$! <strong>Kunci:</strong> Ruas kiri $(S \to B) \to S = B \to S = S$; ruas kanan $S \to (B \to S) = S \to S = B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menguji batas berlakunya hukum asosiatif. Pembahasan cara benar membuka kurung campuran ada di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah satu kesalahan paling sering terjadi dalam penyederhanaan logika (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus kurung pada ekspresi implikasi berantai $p \to q \to r$ tanpa kesepakatan prioritas.</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>D. Menuliskan ulang ekspresi n-variabel tanpa kurung berlebih</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan penulisan konjungsi dan disjungsi umum ($\bigwedge_{i=1}^n p_i$ dan $\bigvee_{i=1}^n p_i$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghilangkan tanda kurung yang tidak perlu pada rangkaian panjang dan menuliskannya dalam notasi ringkas $\bigwedge$ atau $\bigvee$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Generalisasi asosiatif ke $n$ proposisi: $p_1 \land p_2 \land \dots \land p_n$</li>
    <li>Pengenalan notasi terindeks $\bigwedge_{i=1}^n p_i$ dan $\bigvee_{i=1}^n p_i$</li>
    <li>Kapan tanda kurung tetap wajib dipertahankan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkat hukum asosiatif, penulisan konjungsi berantai $p_1 \land p_2 \land \dots \land p_n$ terdefinisi secara tunggal tanpa bergantung pada cara pemasangan tanda kurung, dan dapat disingkat menjadi $\bigwedge_{i=1}^n p_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi blok ekspresi yang seluruh operator luarnya sama.</li>
    <li>Hapus kurung bagian dalam yang berlebihan.</li>
    <li>Pertahankan kurung setiap kali operator di dalam dan di luar berbeda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ekspresi $((p \land q) \land (r \land s)) \land t$ memiliki seluruh operator berupa $\land$, sehingga dapat ditulis ringkas sebagai $p \land q \land r \land s \land t$. Sebaliknya, pada $(p \lor q) \land (r \lor s)$, tanda kurung wajib dipertahankan.</p>
  <ul>
    <li>Hapus hanya tanda kurung yang tidak diperlukan pada $((p \lor q) \lor r) \land (s \lor t)$! <strong>Kunci:</strong> $(p \lor q \lor r) \land (s \lor t)$.</li>
    <li>Tuliskan $p_1 \lor p_2 \lor p_3 \lor p_4$ menggunakan notasi terindeks $\bigvee$! <strong>Kunci:</strong> $\bigvee_{i=1}^4 p_i$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Notasi $\bigwedge$ dan $\bigvee$ di sini digunakan untuk indeks berhingga $n$; kuantor tak hingga berada pada Logika Predikat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi notasi klausa dan minterm pada Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus kurung pada $(p \lor q) \land r$ karena menganggap sama dengan $p \lor q \land r$ (padahal $\land$ mengikat lebih kuat).</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science: Modelling and Reasoning about Systems (2nd ed.).</p>

  </details>

  <details>
  <summary><h3>E. Kombinasi asosiatif dan komutatif dalam pembuktian</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan 4 variabel dengan mengombinasikan pergeseran kurung dan pertukaran urutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggabungkan hukum komutatif dan asosiatif secara tertib dalam bukti dua kolom untuk mereduksi ekspresi multi-variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan langkah asosiatif dan langkah komutatif secara disiplin</li>
    <li>Mereduksi duplikat dan pasangan komplemen pada rumus 4 suku</li>
    <li>Verifikasi akhir melalui pemeriksaan tabel ringkas atau logika kasus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menggabungkan hukum asosiatif dan komutatif, setiap variabel dalam rangkaian operator sejenis murni dapat dipindahkan ke posisi mana saja untuk disederhanakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kelompokkan dengan asosiatif untuk mengisolasi dua suku yang perlu ditukar.</li>
    <li>Tukar dengan komutatif.</li>
    <li>Satukan pasangan kembar atau komplemen dengan idempoten atau negasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \lor q) \lor (\neg p \lor r)$. Dengan asosiatif dan komutatif, kelompokkan $(p \lor \neg p) \lor (q \lor r)$. Karena $p \lor \neg p \equiv T$, maka hasilnya $T \lor (q \lor r) \equiv T$.</p>
  <ul>
    <li>Sederhanakan: $(a \land b) \land (c \land a)$! <strong>Kunci:</strong> $(a \land a) \land (b \land c) \equiv a \land b \land c$.</li>
    <li>Sederhanakan: $(p \lor q) \lor (\neg q \lor p)$! <strong>Kunci:</strong> $(p \lor p) \lor (q \lor \neg q) \equiv p \lor T \equiv T$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 6. Penyebaran antar-operator berbeda ($\land$ terhadap $\lor$ dan sebaliknya) dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan rangkaian hukum dasar satu-operator (Bab 2-6) sebelum masuk ke hukum dua-operator (Bab 7-10).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menuliskan 'hukum asosiatif' untuk baris yang sebenarnya menukar urutan huruf (harusnya hukum komutatif).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Hukum distributif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan distribusi dua arah antara konjungsi dan disjungsi serta perbedaannya dengan distribusi aljabar bilangan.</p>

  <details>
  <summary><h3>A. Menyebarkan konjungsi terhadap disjungsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hukum $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyebarkan konjungsi ke dalam disjungsi maupun memfaktorkan kembali faktor konjungsi yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi distribusi perkalian terhadap penjumlahan: $a(b+c) = ab+ac$</li>
    <li>Arah penyebaran (ekspansi) dan arah pemfaktoran (menarik faktor $p$ keluar)</li>
    <li>Penggunaan untuk mengurai rumus menuju bentuk disjungsi dari konjungsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum distributif pertama menyatakan: $$p \land (q \lor r) \equiv (p \land q) \lor (p \land r).$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk ekspansi: distribusikan $p \land$ ke masing-masing suku di dalam kurung ($q$ dan $r$), pisahkan dengan $\lor$.</li>
    <li>Untuk pemfaktoran: identifikasi literal sama $p$ yang terhubung $\land$ di kedua suku $\lor$, lalu tarik ke luar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ekspansi: $p \land (q \lor \neg p) \equiv (p \land q) \lor (p \land \neg p) \equiv (p \land q) \lor F \equiv p \land q$. Pemfaktoran: $(a \land b) \lor (a \land \neg b) \equiv a \land (b \lor \neg b) \equiv a \land T \equiv a$.</p>
  <ul>
    <li>Faktorkan lalu sederhanakan: $(p \land q) \lor (p \land \neg q)$! <strong>Kunci:</strong> $p \land (q \lor \neg q) \equiv p \land T \equiv p$.</li>
    <li>Sebarkan lalu sederhanakan: $\neg p \land (p \lor q)$! <strong>Kunci:</strong> $(\neg p \land p) \lor (\neg p \land q) \equiv F \lor (\neg p \land q) \equiv \neg p \land q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas distribusi $\land$ terhadap $\lor$. Distribusi $\lor$ terhadap $\land$ dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk mengubah ekspresi campuran di Bab 12 dan dasar konversi DNF pada Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memindahkan operator $\lor$ ke antara dua kurung hasil sehingga menulis $(p \land q) \land (p \land r)$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Boole, G. (1854). An Investigation of the Laws of Thought.</p>

  </details>

  <details>
  <summary><h3>B. Menyebarkan disjungsi terhadap konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hukum dual $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$ yang tidak berlaku pada aritmetika biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menerapkan hukum distributif kedua yang tidak memiliki padanan langsung dalam aritmetika penjumlahan-perkalian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$ berlaku dalam logika tetapi $a + (bc) \neq (a+b)(a+c)$ pada bilangan real</li>
    <li>Pembuktian melalui dua kasus nilai $p$: $p = B$ dan $p = S$</li>
    <li>Pemfaktoran balik untuk memangkas ekspresi CNF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum distributif kedua menyatakan: $$p \lor (q \land r) \equiv (p \lor q) \land (p \lor r).$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk ekspansi: sebarkan $p \lor$ ke masing-masing $q$ dan $r$, lalu hubungkan kedua kurung dengan $\land$.</li>
    <li>Untuk pemfaktoran: tarik suku sama $p \lor$ ke luar tanda kurung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $p \lor (\neg p \land q)$: dengan distributif kedua diperoleh $(p \lor \neg p) \land (p \lor q) \equiv T \land (p \lor q) \equiv p \lor q$. Pemfaktoran: $(x \lor y) \land (x \lor \neg y) \equiv x \lor (y \land \neg y) \equiv x \lor F \equiv x$.</p>
  <ul>
    <li>Buktikan kebenaran $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$ lewat dua kasus nilai $p$! <strong>Kunci:</strong> Jika $p = B$, kiri $= B \lor (q \land r) = B$ dan kanan $= B \land B = B$; jika $p = S$, kiri $= q \land r$ dan kanan $= q \land r$.</li>
    <li>Sederhanakan: $(a \lor b) \land (a \lor \neg b)$! <strong>Kunci:</strong> $a \lor (b \land \neg b) \equiv a \lor F \equiv a$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas distribusi $\lor$ terhadap $\land$. Konversi sistematis ke CNF penuh menjadi bahasan Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keunikan aljabar Boolean dibanding aritmetika biasa serta melengkapi subbab A.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menolak memakai distribusi $\lor$ terhadap $\land$ karena terbawa kebiasaan aljabar sekolah ($a + bc \neq (a+b)(a+c)$).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi dua kurung (bentuk FOIL logika)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada ekspansi $(p \lor q) \land (r \lor s)$ atau $(p \land q) \lor (r \land s)$ secara teratur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengekspansi hasil distribusi antara dua kurung majemuk lalu langsung memangkas suku yang mengandung kontradiksi atau tautologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan distributif dua kali berturut-turut</li>
    <li>Eliminasi suku kontradiksi $(p \land \neg p)$ saat mengekspansi ke bentuk disjungsi</li>
    <li>Eliminasi suku tautologi $(p \lor \neg p)$ saat mengekspansi ke bentuk konjungsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $(p \lor q) \land (r \lor s)$, penerapan distributif dua kali menghasilkan $(p \land r) \lor (p \land s) \lor (q \land r) \lor (q \land s)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pandang kurung pertama sebagai satu blok $A$ lalu sebarkan ke kurung kedua.</li>
    <li>Terapkan distributif kedua kali pada masing-masing suku.</li>
    <li>Bersihkan suku dengan hukum negasi, dominasi, identitas, dan idempoten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ekspansi $(p \lor q) \land (\neg p \lor r) \equiv (p \land \neg p) \lor (p \land r) \lor (q \land \neg p) \lor (q \land r) \equiv F \lor (p \land r) \lor (\neg p \land q) \lor (q \land r) \equiv (p \land r) \lor (\neg p \land q) \lor (q \land r)$ (yang nanti disederhanakan lagi dengan konsensus menjadi $(p \land r) \lor (\neg p \land q)$).</p>
  <ul>
    <li>Ekspansi dan sederhanakan $(p \lor q) \land (p \lor r)$! <strong>Kunci:</strong> $(p \land p) \lor (p \land r) \lor (q \land p) \lor (q \land r) \equiv p \lor (q \land r)$ (atau langsung lewat pemfaktoran distributif kedua).</li>
    <li>Ekspansi $(p \land q) \lor (\neg p \land q)$ lewat pemfaktoran! <strong>Kunci:</strong> $(p \lor \neg p) \land q \equiv T \land q \equiv q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teorema konsensus penuh hanya disinggung sebagai catatan pengayaan; fokus utama adalah ekspansi distributif dua kurung.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran aljabar untuk Bab 12 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyebarkan hanya suku depan-depan dan belakang-belakang lalu melupakan suku silang.</li>
  </ul>

  <p><strong>Sumber:</strong> Munir, R. (2016). Matematika Diskrit; Brown, F. M. (2003). Boolean Reasoning.</p>

  </details>

  <details>
  <summary><h3>D. Memilih arah ekspansi versus pemfaktoran</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada keputusan strategis apakah memperluas rumus atau memfaktorkannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memutuskan kapan harus memakai distributif ke arah ekspansi dan kapan harus memakai arah pemfaktoran untuk mencapai bentuk paling ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri ekspresi yang lebih efisien difaktorkan (munculnya variabel kembar di kedua suku)</li>
    <li>Ciri ekspresi yang lebih efisien diekspansi (munculnya variabel dan negasinya di dalam vs luar kurung)</li>
    <li>Menghindari ledakan ukuran rumus akibat ekspansi yang tak perlu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah pemfaktoran umumnya memperpendek jumlah kemunculan literal (bagus untuk penyederhanaan umum), sedangkan arah ekspansi dibutuhkan ketika dua literal komplemen ($p$ dan $\neg p$) terpisah di dalam dan di luar tanda kurung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah kedua suku memiliki literal identik; jika ya, faktorkan.</li>
    <li>Jika satu literal ada di luar kurung dan negasinya di dalam kurung, ekspansikan agar keduanya bertemu dalam satu suku.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $(p \land q) \lor (p \land r)$, pemfaktoran langsung menghasilkan $p \land (q \lor r)$ (lebih singkat dari 4 literal menjadi 3 literal). Sebaliknya, pada $p \land (\neg p \lor q)$, ekspansi mempertemukan $p \land \neg p \equiv F$ sehingga langsung menyusut menjadi $p \land q$.</p>
  <ul>
    <li>Manakah strategi terbaik untuk $(a \lor b) \land (a \lor c)$ jika tujuannya meminimalkan jumlah literal? <strong>Kunci:</strong> Pemfaktoran menjadi $a \lor (b \land c)$ (3 literal dibanding 4 literal).</li>
    <li>Sederhanakan $\neg r \lor (r \land s)$ dengan memilih arah yang tepat! <strong>Kunci:</strong> Ekspansi distributif kedua menjadi $(\neg r \lor r) \land (\neg r \lor s) \equiv T \land (\neg r \lor s) \equiv \neg r \lor s$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Minimisasi fungsi Boolean menggunakan peta Karnaugh atau metode Quine-McCluskey dibahas pada Buku 07 dan bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih intuisi pemilihan hukum sebelum strategi umum penyederhanaan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Selalu melakukan ekspansi secara membabi buta sehingga rumus berubah dari 3 literal menjadi 8 literal dan makin sulit disederhanakan.</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi tabel kebenaran dan audit distributif</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemeriksaan kebenaran distribusi tiga variabel pada kasus-kasus kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menguji kebenaran transformasi distributif dengan strategi pengecekan kasus tercepat tanpa selalu menulis seluruh 8 baris tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kasus nilai $p = B$ dan $p = S$ pada hukum distributif</li>
    <li>Verifikasi tidak adanya kekeliruan pemakaian kurung</li>
    <li>Latihan integrasi distributif dengan hukum identitas dan komplemen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kasus parsial membagi ruang valuasi menurut nilai variabel utama $p$: jika ekspresi kiri dan kanan identik saat $p = B$ dan juga identik saat $p = S$, maka keduanya ekuivalen untuk seluruh $2^n$ baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan $p = B$ lalu sederhanakan kedua sisi dengan hukum identitas/dominasi.</li>
    <li>Tetapkan $p = S$ lalu sederhanakan kedua sisi.</li>
    <li>Pastikan hasil kedua kasus identik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk menguji $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$: saat $p = B$, kiri $= q \lor r$ dan kanan $= q \lor r$ (sama); saat $p = S$, kiri $= S$ dan kanan $= S \lor S = S$ (sama). Terbukti ekuivalen untuk seluruh 8 baris.</p>
  <ul>
    <li>Gunakan uji dua kasus terhadap $a$ untuk memverifikasi $a \lor (\neg a \land b) \equiv a \lor b$! <strong>Kunci:</strong> Saat $a = B$, kiri $= B$, kanan $= B$; saat $a = S$, kiri $= B \land b = b$, kanan $= S \lor b = b$.</li>
    <li>Sederhanakan: $(p \land (q \lor \neg q)) \lor (p \land q)$! <strong>Kunci:</strong> $p \lor (p \land q)$ (hukum negasi & identitas), lalu dengan distributif $p \land (T \lor q) \equiv p$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 7. Dua Hukum De Morgan dibahas mendalam pada Bab 8 dan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar aljabar yang langsung berpasangan dengan Hukum De Morgan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Keliru menyederhanakan ekspresi saat membagi kasus, misalnya menganggap $S \lor q = S$.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hukum De Morgan pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Hukum De Morgan pertama untuk negasi konjungsi beserta pembuktian, terjemahan bahasa, dan generalisasinya.</p>

  <details>
  <summary><h3>A. Negasi dari konjungsi (p dan q)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada analisis kondisi kapan $\neg(p \land q)$ bernilai benar dan mengapa tidak sama dengan $\neg p \land \neg q$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan syarat nilai kebenaran dari negasi konjungsi $\neg(p \land q)$ dan membantah anggapan salah bahwa negasi konjungsi sama dengan $\neg p \land \neg q$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan $p \land q$ bernilai salah (cukup salah satu atau keduanya salah)</li>
    <li>Konteks sejarah perumusan oleh Augustus De Morgan (1847)</li>
    <li>Bukti penyangkal $\neg(p \land q) \not\equiv \neg p \land \neg q$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Negasi konjungsi $\neg(p \land q)$ bernilai benar ($B$) apabila tidak keduanya benar sekaligus, yaitu saat minimal salah satu dari $p$ atau $q$ bernilai salah ($S$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk membuat $\neg(p \land q)$ bernilai $B$, cukup pilih $p = S$ atau $q = S$ (termasuk keduanya $S$).</li>
    <li>Bandingkan dengan $\neg p \land \neg q$ yang menuntut keduanya salah bersamaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Syarat masuk lab adalah 'memakai jas lab ($p$) dan memakai kacamata pelindung ($q$)'. Seseorang ditolak masuk ($\neg(p \land q)$) apabila ia tidak memakai jas lab, atau tidak memakai kacamata, atau tidak memakai keduanya. Tidak memakai keduanya ($\neg p \land \neg q$) hanyalah salah satu kasus penolakan.</p>
  <ul>
    <li>Pada berapa baris dari 4 baris tabel kebenaran rumus $\neg(p \land q)$ bernilai $B$? <strong>Kunci:</strong> $3$ baris: $(B, S)$, $(S, B)$, dan $(S, S)$.</li>
    <li>Tunjukkan valuasi yang membuat $\neg(p \land q)$ bernilai $B$ tetapi $\neg p \land \neg q$ bernilai $S$! <strong>Kunci:</strong> $(p, q) = (B, S)$ atau $(S, B)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pengenalan negasi konjungsi. Perumusan penuh persamaan De Morgan pertama dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 8 dan langsung berpasangan dengan Hukum De Morgan kedua pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyebarkan tanda $\neg$ seperti tanda minus aljabar biasa sehingga menulis $\neg(p \land q) \equiv \neg p \land \neg q$.</li>
  </ul>

  <p><strong>Sumber:</strong> De Morgan, A. (1847). Formal Logic; Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>B. Penyetaraan menjadi bukan p atau bukan q</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hukum $\neg(p \land q) \equiv \neg p \lor \neg q$ dan generalisasi $n$-variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan menerapkan Hukum De Morgan pertama $\neg(p \land q) \equiv \neg p \lor \neg q$ dalam dua arah (ekspansi negasi dan pemfaktoran negasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi Hukum De Morgan pertama: $\neg(p \land q) \equiv \neg p \lor \neg q$</li>
    <li>Dua arah pemakaian: mendorong $\neg$ ke dalam sambil membalik $\land \to \lor$, dan menarik $\neg$ ke luar sambil membalik $\lor \to \land$</li>
    <li>Generalisasi untuk $n$ proposisi: $\neg(p_1 \land p_2 \land \dots \land p_n) \equiv \neg p_1 \lor \neg p_2 \lor \dots \lor \neg p_n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan pertama menyatakan: $$\neg(p \land q) \equiv \neg p \lor \neg q.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Arah dorong ke dalam: ganti $\neg(A \land B)$ menjadi $(\neg A) \lor (\neg B)$, lalu bersihkan negasi ganda jika muncul.</li>
    <li>Arah tarik ke luar: ganti $(\neg A) \lor (\neg B)$ menjadi $\neg(A \land B)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $\neg(\neg p \land q)$. Dengan De Morgan pertama: $\neg(\neg p) \lor \neg q$. Dengan hukum negasi ganda: $p \lor \neg q$. Untuk tiga variabel: $\neg(p \land q \land r) \equiv \neg p \lor \neg q \lor \neg r$.</p>
  <ul>
    <li>Terapkan Hukum De Morgan pertama dan negasi ganda pada $\neg(p \land \neg q)$! <strong>Kunci:</strong> $\neg p \lor \neg(\neg q) \equiv \neg p \lor q$.</li>
    <li>Tarik tanda negasi ke luar dari $\neg a \lor \neg b \lor \neg c$ menggunakan De Morgan pertama! <strong>Kunci:</strong> $\neg(a \land b \land c)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas Hukum De Morgan pertama pada level proposisional. Versi himpunan $(A \cap B)^c = A^c \cup B^c$ menjadi materi Teori Himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti Bab 8 yang berinteraksi erat dengan negasi ganda (Bab 4) dan implikasi (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menegasikan masing-masing variabel tetapi lupa mengubah tanda $\land$ menjadi $\lor$.</li>
  </ul>

  <p><strong>Sumber:</strong> De Morgan, A. (1847). Formal Logic; Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>C. Contoh penerapan pada kalimat bahasa Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerjemahan negasi kalimat berkonjungsi ('dan') ke dalam bentuk 'atau'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menegasikan pernyataan majemuk berbentuk 'dan' dalam bahasa Indonesia, pertidaksamaan rentang nilai, dan syarat kelulusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola verbal: negasi dari '$p$ dan $q$' adalah 'tidak $p$ atau tidak $q$'</li>
    <li>Negasi pertidaksamaan interval tertutup $a \le x \le b$ menjadi $x < a \lor x > b$</li>
    <li>Penggunaan dalam penulisan kondisi pengecualian (`if (!(a && b))`) pada pemrograman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah interval ganda $a \le x \le b$ bermakna $(x \ge a) \land (x \le b)$. Menurut Hukum De Morgan pertama, negasinya adalah $(x < a) \lor (x > b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah kalimat majemuk menjadi bentuk $p \land q$.</li>
    <li>Terapkan $\neg(p \land q) \equiv \neg p \lor \neg q$.</li>
    <li>Terjemahkan kembali $\neg p$ dan $\neg q$ secara alami ke bahasa Indonesia.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kalimat 'Rani menguasai Python dan SQL' ($p \land q$). Negasinya adalah 'Rani tidak menguasai Python atau Rani tidak menguasai SQL' ($\neg p \lor \neg q$). Untuk pertidaksamaan: negasi dari $0 \le x \le 10$ adalah $x < 0$ atau $x > 10$.</p>
  <ul>
    <li>Tuliskan negasi dari kalimat 'Sistem aman dan cepat' dengan Hukum De Morgan! <strong>Kunci:</strong> Sistem tidak aman atau tidak cepat.</li>
    <li>Tuliskan negasi dari syarat rentang usia $17 < u \le 25$! <strong>Kunci:</strong> $u \le 17$ atau $u > 25$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas negasi kalimat proposisional. Negasi kuantor seperti 'tidak semua' dibahas pada Logika Predikat.</p>

  <h4>Keterkaitan</h4>
  <p>Membekali pembaca menghadapi soal cerita syarat majemuk pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menegasikan $0 \le x \le 10$ menjadi $0 > x > 10$ (interval kosong tak masuk akal; yang benar $x < 0$ atau $x > 10$).</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi tabel kebenaran De Morgan pertama</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian formal keempat baris tabel kebenaran untuk $\neg(p \land q)$ dan $\neg p \lor \neg q$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun tabel kebenaran lengkap dan menunjukkan kesamaan kolom hasil antara $\neg(p \land q)$ dan $\neg p \lor \neg q$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi kolom bertahap: $p, q, p \land q, \neg(p \land q), \neg p, \neg q, \neg p \lor \neg q$</li>
    <li>Perbandingan kolom akhir pada seluruh 4 baris</li>
    <li>Penegasan hubungan dengan tautologi $\neg(p \land q) \leftrightarrow (\neg p \lor \neg q)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kebenaran adalah bukti semantik mutlak untuk Hukum De Morgan pertama dalam logika proposisional klasik karena seluruh $2^2 = 4$ kemungkinan valuasi diperiksa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Isi keempat baris $(B,B), (B,S), (S,B), (S,S)$.</li>
    <li>Hitung kolom $\neg(p \land q)$: hasilnya $(S, B, B, B)$.</li>
    <li>Hitung kolom $\neg p \lor \neg q$: hasilnya $(S, B, B, B)$ dan cocokkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada baris $(B, B)$: $p \land q = B \Rightarrow \neg(p \land q) = S$; $\neg p = S, \neg q = S \Rightarrow \neg p \lor \neg q = S$. Pada baris $(B, S)$: $\neg(B \land S) = B$; $S \lor B = B$. Baris $(S, B)$: $B$ dan $B$. Baris $(S, S)$: $B$ dan $B$.</p>
  <ul>
    <li>Baris manakah yang membuat kedua sisi Hukum De Morgan pertama bernilai salah? <strong>Kunci:</strong> Hanya baris $(p, q) = (B, B)$.</li>
    <li>Jika $p$ dan $q$ keduanya bernilai salah, tuliskan nilai kolom $\neg(p \land q)$ dan $\neg p \lor \neg q$! <strong>Kunci:</strong> Keduanya bernilai benar ($B$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan di sini terbatas pada verifikasi dua variabel. Pembuktian tanpa tabel untuk ekspresi kompleks ada di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan bukti semantik yang melengkapi pemahaman intuitif subbab A-C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah mengisi kolom disjungsi $\neg p \lor \neg q$ pada baris $(B, S)$ menjadi $S$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Audit langkah De Morgan pertama dalam rantai aljabar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemeriksaan ketepatan tanda negasi dan operator saat De Morgan pertama dipakai berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mendeteksi dan memperbaiki kesalahan pemakaian De Morgan pertama di dalam ekspresi majemuk bertingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit satu-per-satu setiap lapisan tanda kurung yang berawalan $\neg$</li>
    <li>Pola kombinasi $\neg(p \land (q \lor r))$ yang menuntut De Morgan pertama dulu baru kedua</li>
    <li>Uji hasil pada dua baris nilai kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali satu tanda $\neg$ melintasi satu operator $\land$, tepat satu perubahan operator ($\land 	o \lor$) terjadi dan setiap operan langsung mendapat satu tanda $\neg$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung jumlah operan di tingkat terluar kurung (bukan di dalam kurung lebih dalam).</li>
    <li>Ubah hanya operator tingkat terluar tersebut.</li>
    <li>Biarkan isi kurung lebih dalam utuh dengan membubuhkan $\neg$ di depannya untuk diproses pada baris berikutnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $\neg(p \land (q \lor r))$, operator terluar adalah $\land$. Langkah 1 (De Morgan pertama): $\neg p \lor \neg(q \lor r)$. Isi $(q \lor r)$ belum dibongkar agar tidak salah tanda. Baru pada Bab 9, $\neg(q \lor r)$ diubah menjadi $\neg q \land \neg r$.</p>
  <ul>
    <li>Tuliskan hasil satu langkah De Morgan pertama dari $\neg((p \lor q) \land r)$! <strong>Kunci:</strong> $\neg(p \lor q) \lor \neg r$.</li>
    <li>Perbaiki langkah salah berikut: $\neg(p \land \neg q) \equiv \neg p \land q$! <strong>Kunci:</strong> Seharusnya $\neg p \lor q$ (tanda $\land$ wajib berubah menjadi $\lor$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 8. Langkah selanjutnya untuk $\neg(p \lor q)$ dibahas penuh pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menggabungkan kedua Hukum De Morgan secara bergantian di Bab 9 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung membalik dua operator sekaligus dalam satu langkah tanpa memproses kurung secara bertingkat.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.); Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Hukum De Morgan kedua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Hukum De Morgan kedua untuk negasi disjungsi beserta pembuktian, terjemahan verbal, dan kombinasi dengan Hukum De Morgan pertama.</p>

  <details>
  <summary><h3>A. Negasi dari disjungsi (p atau q)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada analisis kapan $\neg(p \lor q)$ bernilai benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan syarat nilai kebenaran dari negasi disjungsi $\neg(p \lor q)$ dan membedakannya dari $\neg p \lor \neg q$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan disjungsi $p \lor q$ bernilai salah (hanya ketika keduanya salah sekaligus)</li>
    <li>Mengapa menolak 'p atau q' mengharuskan menolak keduanya</li>
    <li>Bukti penyangkal $\neg(p \lor q) \not\equiv \neg p \lor \neg q$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Negasi disjungsi $\neg(p \lor q)$ bernilai benar ($B$) hanya pada satu kasus tunggal, yaitu ketika $p = S$ dan $q = S$ secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi bahwa menolak pilihan majemuk 'A atau B' berarti menolak A sekaligus menolak B.</li>
    <li>Tunjukkan valuasi $(B, S)$ untuk membantah anggapan salah $\neg(p \lor q) \equiv \neg p \lor \neg q$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika seseorang menyatakan 'Saya tidak akan minum kopi ($p$) atau teh ($q$)', secara logis ia tidak minum kopi dan juga tidak minum teh. Jika ia minum kopi saja ($p = B, q = S$), maka pernyataan $\neg(p \lor q)$ menjadi salah.</p>
  <ul>
    <li>Pada berapa baris tabel kebenaran $\neg(p \lor q)$ bernilai $B$? <strong>Kunci:</strong> Hanya $1$ baris, yaitu $(p, q) = (S, S)$.</li>
    <li>Tunjukkan contoh penyangkal bahwa $\neg(p \lor q) \not\equiv \neg p \lor \neg q$! <strong>Kunci:</strong> Untuk $(p, q) = (B, S)$, ruas kiri $\neg(B \lor S) = S$ sedangkan ruas kanan $S \lor B = B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada makna semantik $\neg(p \lor q)$. Perumusan persamaan formalnya dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris dari Bab 8 subbab A.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira negasi dari 'atau' tetap 'atau' dalam bahasa formal.</li>
  </ul>

  <p><strong>Sumber:</strong> De Morgan, A. (1847). Formal Logic; Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>B. Penyetaraan menjadi bukan p dan bukan q</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hukum $\neg(p \lor q) \equiv \neg p \land \neg q$ dan generalisasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menerapkan Hukum De Morgan kedua dalam dua arah beserta perluasannya untuk $n$ proposisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi Hukum De Morgan kedua: $\neg(p \lor q) \equiv \neg p \land \neg q$</li>
    <li>Generalisasi $n$ variabel: $\neg(p_1 \lor p_2 \lor \dots \lor p_n) \equiv \neg p_1 \land \neg p_2 \land \dots \land \neg p_n$</li>
    <li>Penggabungan dengan hukum negasi ganda untuk menghilangkan negasi di depan kurung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan kedua menyatakan: $$\neg(p \lor q) \equiv \neg p \land \neg q.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Arah dorong ke dalam: ubah $\neg(A \lor B)$ menjadi $(\neg A) \land (\neg B)$.</li>
    <li>Arah tarik ke luar: ubah $(\neg A) \land (\neg B)$ menjadi $\neg(A \lor B)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $\neg(\neg p \lor \neg q)$. Dengan De Morgan kedua: $\neg(\neg p) \land \neg(\neg q)$. Dengan negasi ganda: $p \land q$. Untuk tiga variabel: $\neg(p \lor q \lor r) \equiv \neg p \land \neg q \land \neg r$.</p>
  <ul>
    <li>Sederhanakan $\neg(p \lor \neg q)$ menggunakan De Morgan kedua! <strong>Kunci:</strong> $\neg p \land q$.</li>
    <li>Tarik negasi ke luar dari $\neg x \land \neg y \land \neg z$! <strong>Kunci:</strong> $\neg(x \lor y \lor z)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas Hukum De Morgan kedua pada proposisi. Bentuk himpunan $(A \cup B)^c = A^c \cap B^c$ dibahas di Teori Himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dua Hukum De Morgan yang menjadi inti judul Buku 06.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengubah $\lor$ menjadi $\land$ tetapi lupa menegasikan salah satu variabelnya.</li>
  </ul>

  <p><strong>Sumber:</strong> De Morgan, A. (1847). Formal Logic; Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kalimat 'tidak keduanya' dan 'tidak satu pun'</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada nuansa bahasa Indonesia untuk membedakan 'tidak $p$ dan tidak $q$' dari 'tidak keduanya'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menerjemahkan ungkapan 'bukan A maupun B', 'tidak satu pun dari A atau B', serta membedakannya dari 'tidak keduanya'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan verbal $\neg(p \lor q) \equiv \neg p \land \neg q$: 'bukan $p$ maupun $q$' / 'baik $p$ maupun $q$ tidak terjadi'</li>
    <li>Perbedaan tegas dengan 'tidak keduanya' yang berarti $\neg(p \land q) \equiv \neg p \lor \neg q$</li>
    <li>Aplikasi dalam syarat validasi formulir (tidak boleh kosong semua vs tidak boleh terisi keduanya)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bahasa Indonesia formal: 'tidak satu pun dari $p$ atau $q$' = $\neg(p \lor q) \equiv \neg p \land \neg q$; sedangkan 'tidak keduanya' = $\neg(p \land q) \equiv \neg p \lor \neg q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi apakah kalimat menolak gabungan 'atau' ($\neg(p \lor q)$) atau menolak kebersamaan 'dan' ($\neg(p \land q)$).</li>
    <li>Terjemahkan ke bentuk simbolik lalu terapkan De Morgan yang sesuai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Aturan formulir: 'Kolom telepon ($p$) dan email ($q$) tidak boleh kosong bersamaan.' Jika $a$: telepon kosong dan $b$: email kosong, larangan ini adalah $\neg(a \land b) \equiv \neg a \lor \neg b$ (minimal salah satu harus diisi). Sebaliknya, aturan 'tidak boleh membawa makanan ($m$) maupun minuman ($n$)' adalah $\neg(m \lor n) \equiv \neg m \land \neg n$ (keduanya dilarang).</p>
  <ul>
    <li>Terjemahkan dan ubah dengan De Morgan: 'Tidak benar bahwa pintu terkunci atau jendela terbuka'! <strong>Kunci:</strong> $\neg(p \lor q) \equiv \neg p \land \neg q$: pintu tidak terkunci dan jendela tidak terbuka.</li>
    <li>Apakah kalimat 'Ia tidak kaya dan tidak terkenal' ekuivalen dengan 'Ia tidak sekaligus kaya dan terkenal'? <strong>Kunci:</strong> Tidak; yang pertama $\neg p \land \neg q \equiv \neg(p \lor q)$, sedangkan yang kedua $\neg(p \land q)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemetaan bahasa baku; nuansa implisit di luar makna literal berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk menghindari kesalahan terjemahan pada soal cerita Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan 'tidak keduanya' dengan 'tidak satu pun' padahal keduanya adalah pasangan Hukum De Morgan yang berbeda.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi tabel kebenaran De Morgan kedua</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada bukti semantik empat baris untuk $\neg(p \lor q) \equiv \neg p \land \neg q$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun tabel kebenaran lengkap Hukum De Morgan kedua dan memverifikasi kesamaan nilai kolom akhirnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian kolom $p, q, p \lor q, \neg(p \lor q), \neg p, \neg q, \neg p \land \neg q$</li>
    <li>Pencocokan hasil $(S, S, S, B)$ pada keempat baris</li>
    <li>Verifikasi komplementer dengan Hukum De Morgan pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada seluruh 4 valuasi $(B,B), (B,S), (S,B), (S,S)$, baik $\neg(p \lor q)$ maupun $\neg p \land \neg q$ menghasilkan deret nilai $(S, S, S, B)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $p \lor q = (B, B, B, S)$ lalu negasikan menjadi $(S, S, S, B)$.</li>
    <li>Hitung $\neg p = (S, S, B, B)$ dan $\neg q = (S, B, S, B)$, lalu konjungsikan menjadi $(S, S, S, B)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Baris kritis $(S, S)$: $\neg(S \lor S) = \neg S = B$; $\neg S \land \neg S = B \land B = B$. Baris lainnya $(B,B), (B,S), (S,B)$ seluruhnya menghasilkan $S$ pada kedua kolom.</p>
  <ul>
    <li>Hitung nilai kedua sisi Hukum De Morgan kedua untuk $(p, q) = (S, B)$! <strong>Kunci:</strong> $\neg(S \lor B) = S$ dan $\neg S \land \neg B = B \land S = S$.</li>
    <li>Mengapa kolom hasil Hukum De Morgan kedua adalah kebalikan tepat dari baris $(B, B)$ pada De Morgan pertama? <strong>Kunci:</strong> De Morgan pertama hanya salah di $(B, B)$, sedangkan De Morgan kedua hanya benar di $(S, S)$ (sifat dualitas Bab 19).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tabel dua variabel. Bukti aljabar tanpa tabel untuk rumus lebih besar ada di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembuktian semantik kedua Hukum De Morgan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menghitung $S \land B$ menjadi $B$ pada tabel kebenaran.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Menggabungkan De Morgan pertama dan kedua secara bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan ekspresi bertingkat yang memadukan kedua Hukum De Morgan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mendorong tanda negasi menembus beberapa lapisan kurung campuran ($\land$ dan $\lor$) hingga hanya menempel pada atom (Bentuk Normal Negasi/NNF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur mendorong negasi dari kurung terluar ke kurung terdalam</li>
    <li>Pengenalan singkat Bentuk Normal Negasi (<em>Negation Normal Form</em>) sebagai hasil akhir dorongan De Morgan</li>
    <li>Pencatatan alasan hukum De Morgan pertama vs kedua secara akurat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu rumus berada dalam bentuk negasi terdorong penuh apabila setiap tanda $\neg$ hanya bekerja langsung pada variabel atomik (literal), tanpa ada $\neg$ di depan tanda kurung majemuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi operator biner terluar di dalam kurung yang diawali $\neg$.</li>
    <li>Terapkan De Morgan pertama (jika $\land$) atau kedua (jika $\lor$).</li>
    <li>Ulangi untuk setiap sub-kurung yang masih berawalan $\neg$, lalu bersihkan dengan negasi ganda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dorong negasi pada $\neg(p \lor (q \land \neg r))$.<br>1. $\neg p \land \neg(q \land \neg r)$ (De Morgan kedua)<br>2. $\neg p \land (\neg q \lor \neg\neg r)$ (De Morgan pertama)<br>3. $\neg p \land (\neg q \lor r)$ (negasi ganda).</p>
  <ul>
    <li>Dorong seluruh negasi ke dalam atom: $\neg((p \land q) \lor \neg r)$! <strong>Kunci:</strong> $\neg(p \land q) \land r \equiv (\neg p \lor \neg q) \land r$.</li>
    <li>Dorong seluruh negasi ke dalam atom: $\neg(p \land (\neg q \lor r))$! <strong>Kunci:</strong> $\neg p \lor (q \land \neg r)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengembangan lanjut dari NNF menuju DNF/CNF kanonik dibahas lengkap pada Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik puncak dari rangkaian Bab 8-9 yang akan langsung dipakai pada Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar menamai De Morgan pertama dan kedua saat menuliskan alasan bukti dua kolom.</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science; Enderton, H. B. (2001). A Mathematical Introduction to Logic.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Hukum absorpsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan hukum penyerapan yang memangkas sub-rumus berlebih ketika sebuah variabel muncul sekaligus di dalam dan di luar kurung beroperator berbeda.</p>

  <details>
  <summary><h3>A. Bentuk pertama dan kedua hukum absorpsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada $p \lor (p \land q) \equiv p$ dan $p \land (p \lor q) \equiv p$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan mengenali kedua bentuk hukum absorpsi dalam rumus logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi absorpsi disjungsi: $p \lor (p \land q) \equiv p$</li>
    <li>Bunyi absorpsi konjungsi: $p \land (p \lor q) \equiv p$</li>
    <li>Bukti aljabar hukum absorpsi memakai identitas dan distributif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum absorpsi (penyerapan) menyatakan bahwa untuk setiap proposisi $p$ dan $q$: $$p \lor (p \land q) \equiv p \qquad \text{dan} \qquad p \land (p \lor q) \equiv p.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah variabel tunggal $p$ di luar kurung juga muncul identik di dalam kurung.</li>
    <li>Pastikan operator di luar kurung berlawanan dengan operator di dalam kurung ($\lor$ dengan $\land$, atau sebaliknya).</li>
    <li>Jika ya, seluruh isi kurung 'diserap' sehingga tersisa $p$ saja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bukti aljabar $p \lor (p \land q)$: tulis $p$ sebagai $p \land T$ (identitas), lalu $(p \land T) \lor (p \land q) \equiv p \land (T \lor q)$ (distributif) $\equiv p \land T$ (dominasi) $\equiv p$ (identitas).</p>
  <ul>
    <li>Buktikan secara aljabar bahwa $p \land (p \lor q) \equiv p$! <strong>Kunci:</strong> $(p \lor F) \land (p \lor q) \equiv p \lor (F \land q) \equiv p \lor F \equiv p$.</li>
    <li>Sederhanakan: $(a \land b) \lor ((a \land b) \land c)$! <strong>Kunci:</strong> $a \land b$ (dengan memandang $p = a \land b$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembuktian dan bentuk dasar absorpsi. Bentuk dengan negasi ($p \lor (\neg p \land q)$) dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jalan pintas paling kuat setelah distributif (Bab 7) dalam penyederhanaan rumus.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan absorpsi ketika kedua tanda operator sama, padahal $p \lor (p \lor q) \equiv p \lor q$ (bukan $p$).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Contoh intuitif dan pemangkasan syarat berlebih</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada contoh sehari-hari mengapa syarat yang lebih sempit terserap oleh syarat yang lebih umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan hukum absorpsi pada aturan nyata dan menghilangkan syarat yang mubazir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh verbal $p \lor (p \land q) \equiv p$</li>
    <li>Contoh verbal $p \land (p \lor q) \equiv p$</li>
    <li>Pengurangan jumlah gerbang logika atau uji `if` melalui absorpsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam analisis aturan, menambahkan kondisi 'atau ($p$ dan $q$)' pada syarat '$p$' tidak memperluas himpunan kasus yang diterima, karena setiap kasus ($p$ dan $q$) sudah otomatis memenuhi $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah aturan menjadi simbolik $p, q$.</li>
    <li>Jika ada klausul yang memuat syarat utama ditambah syarat ekstra yang diserap, hapus klausul ekstra tersebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Aturan diskon berbunyi: 'Pelanggan mendapat diskon jika membeli produk A ($p$), atau jika membeli produk A dan membawa kupon ($p \land q$).' Aturan ini ekuivalen dengan cukup 'membeli produk A ($p$)' karena orang yang membawa kupon sekaligus membeli produk A sudah otomatis mendapat diskon.</p>
  <ul>
    <li>Sederhanakan syarat program: `if (admin && (admin || editor))`! <strong>Kunci:</strong> `if (admin)`.</li>
    <li>Sederhanakan syarat: `valid = lulus || (lulus && peringkat_atas)`! <strong>Kunci:</strong> `valid = lulus`.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan di sini berfokus pada proposisi murni. Optimasi cabang kompleks dengan banyak variabel dibahas pada Bab 14 dan Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan nyata hukum absorpsi dalam menyederhanakan regulasi dan kode program.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyederhanakan $p \lor (q \land r)$ secara paksa padahal tidak ada variabel yang sama di luar dan di dalam kurung.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.); Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

  <details>
  <summary><h3>C. Pola absorpsi negasi (eliminasi literal berlawanan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pola turunan $p \lor (\neg p \land q) \equiv p \lor q$ dan $p \land (\neg p \lor q) \equiv p \land q$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan dan menerapkan pola absorpsi bernegasi untuk menghapus kemunculan literal berlawanan di dalam kurung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pertama: $p \lor (\neg p \land q) \equiv p \lor q$</li>
    <li>Pola kedua: $p \land (\neg p \lor q) \equiv p \land q$</li>
    <li>Mengapa tidak boleh langsung disederhanakan menjadi $p$ saja seperti absorpsi biasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila variabel di dalam kurung adalah negasi dari variabel di luar kurung, variabel di dalam kurung saja yang hilang (bukan seluruh isi kurung): $$p \lor (\neg p \land q) \equiv p \lor q, \qquad p \land (\neg p \lor q) \equiv p \land q.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Terapkan distributif untuk mempertemukan $p$ dan $\neg p$.</li>
    <li>Gunakan hukum negasi ($T$ atau $F$) diikuti identitas untuk menghilangkan $\neg p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $p \lor (\neg p \land q)$: dengan distributif menjadi $(p \lor \neg p) \land (p \lor q) \equiv T \land (p \lor q) \equiv p \lor q$. Perhatikan hasilnya tetap memuat $q$, tidak hilang menjadi $p$.</p>
  <ul>
    <li>Sederhanakan: $\neg p \lor (p \land q)$! <strong>Kunci:</strong> $\neg p \lor q$.</li>
    <li>Sederhanakan: $a \land (\neg a \lor b)$! <strong>Kunci:</strong> $(a \land \neg a) \lor (a \land b) \equiv F \lor (a \land b) \equiv a \land b$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pola ini adalah akibat langsung distributif dan negasi; wajib dibedakan dari absorpsi standar subbab A.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering muncul saat menyederhanakan ekspresi implikasi setelah Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus seluruh kurung $(\neg p \land q)$ menjadi $p$ saja seolah-olah sama dengan absorpsi standar.</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi absorpsi dengan tabel dan uji kasus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian tabel 4 baris dan uji nilai kritis bagi kedua hukum absorpsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan kebenaran hukum absorpsi serta pola absorpsi negasi lewat tabel kebenaran atau uji dua kasus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kebenaran 4 baris untuk $p \lor (p \land q)$ vs $p$</li>
    <li>Tabel kebenaran 4 baris untuk $p \land (p \lor q)$ vs $p$</li>
    <li>Memeriksa kasus $p = B$ dan $p = S$ secara cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada uji dua kasus, substitusi $p = B$ ke $p \lor (p \land q)$ langsung memberi $B \lor q \equiv B = p$, dan substitusi $p = S$ memberi $S \lor (S \land q) \equiv S \lor S = S = p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji kasus $p = B$ pada kedua sisi.</li>
    <li>Uji kasus $p = S$ pada kedua sisi.</li>
    <li>Pastikan hasil cocok tanpa bergantung pada nilai $q$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $p \land (p \lor q)$: saat $p = B$, $B \land (B \lor q) = B \land B = B = p$; saat $p = S$, $S \land (S \lor q) = S \land q = S = p$.</p>
  <ul>
    <li>Uji dua kasus terhadap $p$ untuk memverifikasi $p \lor (\neg p \land q) \equiv p \lor q$! <strong>Kunci:</strong> Saat $p = B$, kiri $= B$, kanan $= B$; saat $p = S$, kiri $= S \lor (B \land q) = q$, kanan $= S \lor q = q$.</li>
    <li>Jika $p = S, q = B$, berapakah nilai $p \lor (p \land q)$ dibandingkan dengan $p \lor (\neg p \land q)$? <strong>Kunci:</strong> Yang pertama $S$, yang kedua $B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas verifikasi dua variabel. Kasus banyak suku dibahas pada Bab 12 dan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan perbedaan antara absorpsi biasa dan absorpsi bernegasi secara semantik.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar hasil kedua pola saat $p = S$ dan $q = B$.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Latihan campuran absorpsi dalam rantai aljabar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pengenalan pola absorpsi yang tersembunyi setelah hukum komutatif atau asosiatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menata ulang ekspresi menggunakan komutatif/asosiatif lalu mengeksekusi absorpsi dengan benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali $(q \land p) \lor p$ sebagai bentuk komutatif dari absorpsi</li>
    <li>Menyederhanakan tiga suku menjadi satu atau dua suku lewat absorpsi berulang</li>
    <li>Pencatatan alasan hukum yang presisi di tiap langkah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ekspresi panjang, pola absorpsi sering tersembunyi dalam urutan terbalik seperti $(q \lor p) \land p$ atau terpisah oleh suku lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kelompokkan suku yang memuat variabel sama dengan asosiatif dan komutatif.</li>
    <li>Terapkan hukum absorpsi untuk memangkas kurung yang terserap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $p \lor (q \land p) \lor (r \land p)$. Dengan komutatif pada tiap kurung diperoleh $p \lor (p \land q) \lor (p \land r)$. Absorpsi pertama menyerap $(p \land q)$ menjadi $p \lor (p \land r)$, lalu absorpsi kedua menghasilkan $p$.</p>
  <ul>
    <li>Sederhanakan: $(q \lor p) \land p$ dengan menyebutkan hukum yang dipakai! <strong>Kunci:</strong> $p \land (p \lor q)$ (komutatif) $\equiv p$ (absorpsi).</li>
    <li>Sederhanakan: $(p \lor q) \lor ((p \lor q) \land r)$! <strong>Kunci:</strong> $p \lor q$ (absorpsi dengan $A = p \lor q$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 10. Pengubahan operator implikasi menjadi disjungsi dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh hukum dasar aljabar Boolean ($\neg, \land, \lor$) sebelum menerjemahkan operator $\to$ dan $\leftrightarrow$ pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis hasil absorpsi sebagai $T$ atau $F$ padahal hasilnya adalah $p$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Hukum implikasi menjadi disjungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan eliminasi implikasi p -> q menjadi bukan p atau q beserta negasi implikasi, kontraposisi, dan penguraian biimplikasi.</p>

  <details>
  <summary><h3>A. Arti bersyarat: jika p maka q</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada peninjauan kembali kapan implikasi $p \to q$ bernilai salah sebagai jembatan ke disjungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghubungkan kondisi salah tunggal dari $p \to q$ (yaitu $p = B, q = S$) dengan rumus $\neg p \lor q$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meninjau syarat salah tunggal $p \to q$: hanya saat $p = B$ dan $q = S$</li>
    <li>Mencari disjungsi yang juga hanya salah saat $p = B$ dan $q = S$, yaitu $\neg p \lor q$</li>
    <li>Verifikasi ketiga baris lainnya yang bernilai benar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $p \to q$ bernilai salah hanya ketika premis $p$ benar dan konklusi $q$ salah. Nilai kebenaran ini identik dengan $\neg p \lor q$ yang hanya salah ketika $\neg p = S$ (artinya $p = B$) dan $q = S$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi premis $p$ dan konklusi $q$ dalam implikasi.</li>
    <li>Ingat bahwa $p \to q$ benar apabila premis salah ($\neg p$) atau konklusi benar ($q$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Janji 'Jika hari hujan ($p$), saya membawa payung ($q$)' hanya diingkari saat hari hujan tetapi tidak membawa payung ($p = B, q = S$). Artinya, janji itu terpenuhi asalkan 'hari tidak hujan atau saya membawa payung' ($\neg p \lor q$).</p>
  <ul>
    <li>Pada kondisi $(p, q)$ manakah rumus $p \to q$ dan $\neg p \lor q$ sama-sama bernilai salah? <strong>Kunci:</strong> Hanya saat $p = B$ dan $q = S$.</li>
    <li>Jika $p = S$ dan $q = S$, berapakah nilai $\neg p \lor q$ dan apakah cocok dengan $p \to q$? <strong>Kunci:</strong> $\neg S \lor S = B \lor S = B$, cocok dengan $S \to S = B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Definisi dasar dan nuansa bahasa sehari-hari dari implikasi dibahas lebih panjang pada Buku 04. Fokus Bab 11 adalah transformasi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 11 agar seluruh rumus berpanah ($\to$) dapat diubah menjadi $(\neg, \lor, \land)$.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $p \to q$ ekuivalen dengan $p \land q$ karena salah menafsirkan janji sebagai jaminan bahwa $p$ terjadi.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>B. Hukum implikasi: p ke q setara bukan p atau q</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerapan aljabar $p \to q \equiv \neg p \lor q$ pada berbagai bentuk premis dan konklusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengubah implikasi tunggal maupun bertingkat menjadi ekspresi yang hanya memuat $\neg, \land, \lor$ menggunakan hukum implikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus utama: $p \to q \equiv \neg p \lor q$</li>
    <li>Penerapan saat premis sudah berupa negasi: $\neg p \to q \equiv \neg\neg p \lor q \equiv p \lor q$</li>
    <li>Penguraian implikasi bersarang: $p \to (q \to r) \equiv \neg p \lor (\neg q \lor r) \equiv (p \land q) \to r$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum implikasi menyatakan: $$p \to q \equiv \neg p \lor q.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Negasikan seluruh premis (gunakan kurung bila premis majemuk).</li>
    <li>Ubah tanda $\to$ menjadi $\lor$.</li>
    <li>Salin konklusi apa adanya tanpa mengubah tandanya, lalu sederhanakan negasi ganda bila ada.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ubah $(p \land q) \to r$ menjadi disjungsi: $\neg(p \land q) \lor r$. Dengan Hukum De Morgan pertama: $(\neg p \lor \neg q) \lor r \equiv \neg p \lor \neg q \lor r$.</p>
  <ul>
    <li>Ubah $\neg p \to \neg q$ menjadi bentuk disjungsi sederhana! <strong>Kunci:</strong> $\neg(\neg p) \lor \neg q \equiv p \lor \neg q$.</li>
    <li>Buktikan bahwa $p \to (q \to r) \equiv (p \land q) \to r$ (hukum eksporasi/imporasi)! <strong>Kunci:</strong> Kiri $= \neg p \lor (\neg q \lor r) \equiv (\neg p \lor \neg q) \lor r \equiv \neg(p \land q) \lor r \equiv (p \land q) \to r$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penghilangan tanda $\to$. Negasi implikasi dibahas khusus pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 04 dengan alat aljabar Buku 06 (Bab 4, 8, 9, dan 12).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menegasikan konklusi $q$ alih-alih premis $p$, sehingga menulis $p \lor \neg q$ (salah).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Enderton, H. B. (2001). A Mathematical Introduction to Logic.</p>

  </details>

  <details>
  <summary><h3>C. Negasi implikasi dan kontraposisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan $\neg(p \to q) \equiv p \land \neg q$ dan $p \to q \equiv \neg q \to \neg p$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menurunkan negasi implikasi dan kontraposisi secara aljabar menggunakan hukum implikasi, De Morgan, dan negasi ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan negasi implikasi: $\neg(p \to q) \equiv \neg(\neg p \lor q) \equiv p \land \neg q$</li>
    <li>Mengapa negasi dari 'jika $p$ maka $q$' bukan sebuah implikasi lagi melainkan konjungsi</li>
    <li>Penurunan kontraposisi: $p \to q \equiv \neg p \lor q \equiv q \lor \neg p \equiv \neg(\neg q) \lor \neg p \equiv \neg q \to \neg p$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua identitas kunci turunan hukum implikasi adalah: $$\neg(p \to q) \equiv p \land \neg q \qquad \text{dan} \qquad p \to q \equiv \neg q \to \neg p.$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk menegasikan $p \to q$: ubah menjadi $\neg(\neg p \lor q)$, terapkan De Morgan kedua menjadi $\neg\neg p \land \neg q$, lalu bersihkan menjadi $p \land \neg q$.</li>
    <li>Untuk kontraposisi: balik posisi dan negasikan keduanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Negasi dari 'Jika nilai $\ge 75$, siswa lulus' adalah 'Nilai $\ge 75$ dan siswa tidak lulus' ($p \land \neg q$). Kontraposisinya adalah 'Jika siswa tidak lulus, maka nilainya $< 75$' ($\neg q \to \neg p$).</p>
  <ul>
    <li>Tuliskan negasi dari $(p \lor q) \to r$ tanpa tanda panah maupun negasi di depan kurung! <strong>Kunci:</strong> $(p \lor q) \land \neg r$.</li>
    <li>Buktikan dengan rantai aljabar bahwa $\neg p \to q \equiv \neg q \to p$! <strong>Kunci:</strong> $\neg p \to q \equiv p \lor q \equiv q \lor p \equiv \neg(\neg q) \lor p \equiv \neg q \to p$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan aplikasi kontraposisi dalam metode pembuktian matematika dibahas pada rumpun 03. Pembuktian Matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan hukum implikasi dengan De Morgan kedua dan negasi ganda secara utuh.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menegasikan 'jika $p$ maka $q$' menjadi 'jika $p$ maka tidak $q$' ($p \to \neg q$), padahal itu tidak ekuivalen saat $p = S$.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>D. Menguraikan biimplikasi menjadi negasi, dan, atau</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyetaraan $p \leftrightarrow q \equiv (p \to q) \land (q \to p) \equiv (\neg p \lor q) \land (\neg q \lor p)$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menguraikan biimplikasi ($\leftrightarrow$) menjadi konjungsi/disjungsi dan membuktikan bentuk ekuivalen $(p \land q) \lor (\neg p \land \neg q)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi biimplikasi sebagai dua implikasi berlawanan: $(p \to q) \land (q \to p)$</li>
    <li>Eliminasi kedua tanda panah menghasilkan $(\neg p \lor q) \land (\neg q \lor p)$</li>
    <li>Ekspansi distributif menghasilkan $(p \land q) \lor (\neg p \land \neg q)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biimplikasi $p \leftrightarrow q$ memenuhi dua bentuk ekuivalen utama tanpa tanda panah: $$p \leftrightarrow q \equiv (\neg p \lor q) \land (\neg q \lor p) \equiv (p \land q) \lor (\neg p \land \neg q).$$</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah $p \leftrightarrow q$ menjadi $(p \to q) \land (q \to p)$.</li>
    <li>Terapkan hukum implikasi pada kedua kurung.</li>
    <li>Jika dibutuhkan bentuk DNF, distribusikan dan hapus suku kontradiksi $(p \land \neg p)$ dan $(q \land \neg q)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ekspansi $(\neg p \lor q) \land (\neg q \lor p)$: $(\neg p \land \neg q) \lor (\neg p \land p) \lor (q \land \neg q) \lor (q \land p) \equiv (\neg p \land \neg q) \lor F \lor F \lor (p \land q) \equiv (p \land q) \lor (\neg p \land \neg q)$.</p>
  <ul>
    <li>Tunjukkan secara aljabar bahwa $\neg(p \leftrightarrow q) \equiv (p \land \neg q) \lor (\neg p \land q)$ (yaitu $p \oplus q$)! <strong>Kunci:</strong> Negasikan $(p \land q) \lor (\neg p \land \neg q)$ dengan De Morgan: $(\neg p \lor \neg q) \land (p \lor q)$, lalu distribusikan menjadi $(\neg p \land q) \lor (p \land \neg q)$.</li>
    <li>Evaluasi $(\neg p \lor q) \land (\neg q \lor p)$ pada $(p, q) = (S, S)$! <strong>Kunci:</strong> $(B \lor S) \land (B \lor S) = B$, sesuai dengan $S \leftrightarrow S = B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan biimplikasi sebagai dasar definisi dan ekuivalensi kalimat dibahas pada Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan seluruh lima perangkai standar ($\neg, \land, \lor, \to, \leftrightarrow$) dapat disederhanakan dengan hukum yang sama.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memproses arah sebaliknya $q \to p$ saat menguraikan $p \leftrightarrow q$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Brown, F. M. (2003). Boolean Reasoning.</p>

  </details>

  <details>
  <summary><h3>E. Latihan eliminasi implikasi dan biimplikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan rumus campuran yang memuat $\to$ dan $\leftrightarrow$ menjadi bentuk minimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghilangkan seluruh operator $\to$ dan $\leftrightarrow$ dari suatu rumus lalu menyederhanakannya menggunakan Bab 2-10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan standar: eliminasi $\leftrightarrow$, eliminasi $\to$, dorong $\neg$ (De Morgan), lalu sederhanakan</li>
    <li>Menguji apakah suatu rumus implikasi majemuk sebenarnya tautologi</li>
    <li>Verifikasi hasil pada satu atau dua valuasi kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi kanonik penyederhanaan ekspresi logis lengkap selalu dimulai dengan menghilangkan perangkai turunan ($\leftrightarrow$ dan $\to$) agar seluruh hukum Boolean dapat diterapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ganti setiap $A \leftrightarrow B$ dengan $(A \to B) \land (B \to A)$.</li>
    <li>Ganti setiap $A \to B$ dengan $\neg A \lor B$.</li>
    <li>Dorong semua negasi dengan De Morgan dan sederhanakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \to q) \land (p \to \neg q)$.<br>1. $(\neg p \lor q) \land (\neg p \lor \neg q)$ (hukum implikasi)<br>2. $\neg p \lor (q \land \neg q)$ (hukum distributif)<br>3. $\neg p \lor F$ (hukum negasi)<br>4. $\neg p$ (hukum identitas disjungsi).</p>
  <ul>
    <li>Buktikan secara aljabar bahwa $((p \to q) \land p) \to q$ adalah tautologi ($T$)! <strong>Kunci:</strong> $\neg((\neg p \lor q) \land p) \lor q \equiv \neg(p \land q) \lor q \equiv (\neg p \lor \neg q) \lor q \equiv \neg p \lor T \equiv T$.</li>
    <li>Sederhanakan: $p \to (p \lor q)$! <strong>Kunci:</strong> $\neg p \lor (p \lor q) \equiv (\neg p \lor p) \lor q \equiv T \lor q \equiv T$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 11. Strategi sistematis penyederhanaan umum dirumuskan pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh gudang hukum ekuivalensi proposisional (Bab 2-11) sebelum masuk ke sintesis Bab 12-13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menerapkan distributif atau komutatif pada rumus yang masih memuat tanda $\to$.</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science; Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Menyederhanakan rumus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh hukum dari Bab 2-11 ke dalam strategi penyederhanaan langkah demi langkah beserta kriteria bentuk paling sederhana.</p>

  <details>
  <summary><h3>A. Memilih hukum yang tepat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pengenalan pola (pattern matching) untuk menentukan hukum berikutnya yang paling efektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca struktur terluar rumus dan memilih hukum penyetaraan paling tepat tanpa menebak-nebak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar isyarat pola: tanda $\to/\leftrightarrow$ (Bab 11), $\neg(\dots)$ (De Morgan), $\neg\neg$ (negasi ganda), $T/F$ (identitas/dominasi), $A$ dengan $A$ (idempoten/absorpsi)</li>
    <li>Prioritas penerapan agar ukuran rumus cenderung mengecil, bukan membesar</li>
    <li>Mengetahui kapan berhenti (tidak ada pola reduksi lagi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses penyederhanaan bertujuan meminimalkan jumlah kemunculan variabel (literal) dan jumlah perangkai dalam suatu rumus tanpa mengubah nilai kebenarannya pada valuasi mana pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Isyarat 1: Ada $\to$ atau $\leftrightarrow$ $\Rightarrow$ eliminasi panah.</li>
    <li>Isyarat 2: Ada $\neg$ di depan kurung $\Rightarrow$ De Morgan; ada $\neg\neg$ $\Rightarrow$ negasi ganda.</li>
    <li>Isyarat 3: Ada konstanta $T/F$ atau pasangan $(A, \neg A)$ $\Rightarrow$ negasi/dominasi/identitas.</li>
    <li>Isyarat 4: Ada literal berulang $\Rightarrow$ idempoten, absorpsi, atau pemfaktoran distributif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $\neg(\neg p \lor (p \land q))$, isyarat terkuat adalah negasi di depan kurung. Langkah 1: $\neg\neg p \land \neg(p \land q)$ (De Morgan kedua). Langkah 2: $p \land (\neg p \lor \neg q)$ (negasi ganda & De Morgan pertama). Langkah 3: $(p \land \neg p) \lor (p \land \neg q) \equiv p \land \neg q$.</p>
  <ul>
    <li>Sebutkan hukum pertama yang paling tepat untuk: (a) $\neg(p \to q)$, (b) $p \lor (p \land q)$, (c) $(p \land q) \lor (p \land r)$! <strong>Kunci:</strong> (a) hukum implikasi, (b) hukum absorpsi, (c) hukum distributif (pemfaktoran).</li>
    <li>Mengapa menyederhanakan $(p \lor q) \land (p \lor \neg q)$ tidak perlu mengekspansi menjadi 4 suku? <strong>Kunci:</strong> Karena pola faktor bersama $p \lor$ langsung memberi $p \lor (q \land \neg q) \equiv p$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas heuristik penyederhanaan umum. Algoritma minimisasi mekanis (K-map/Quine-McCluskey) berada pada Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Mengorganisasi semua hukum dari Bab 2-11 menjadi satu alur kerja yang koheren.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melakukan ekspansi distributif pada ekspresi yang sebenarnya bisa langsung dipangkas dengan absorpsi atau dominasi.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur penyederhanaan langkah demi langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada tata tulis satu hukum per baris dengan alasan yang jelas dan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengeksekusi penyederhanaan rumus secara disiplin dalam format vertikal beranotasi sehingga mudah diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan satu transformasi atomik per baris</li>
    <li>Menjaga integritas tanda kurung pada setiap langkah antara</li>
    <li>Menggunakan substitusi huruf bantu ($A, B$) untuk memperjelas struktur rumus bersarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai penyederhanaan yang sah adalah barisan rumus $E_0 \equiv E_1 \equiv E_2 \equiv \dots \equiv E_k$ di mana setiap transisi $E_i \equiv E_{i+1}$ dibenarkan tepat oleh satu hukum atau aplikasi substitusi yang disebutkan namanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Salin rumus awal sebagai baris 0.</li>
    <li>Tulis satu transformasi pada baris berikutnya beserta nama hukumnya di sisi kanan.</li>
    <li>Hentikan proses setelah tercapai bentuk yang lebih ringkas atau konstanta ($T$/$F$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \lor q) \land \neg(\neg p \land q)$.<br>1. $(p \lor q) \land (\neg\neg p \lor \neg q)$ (De Morgan pertama)<br>2. $(p \lor q) \land (p \lor \neg q)$ (negasi ganda)<br>3. $p \lor (q \land \neg q)$ (distributif, pemfaktoran)<br>4. $p \lor F$ (hukum negasi)<br>5. $p$ (hukum identitas disjungsi).</p>
  <ul>
    <li>Sederhanakan dengan format baris beranotasi: $p \lor \neg(p \lor \neg q)$! <strong>Kunci:</strong> $p \lor (\neg p \land q)$ (De Morgan kedua & negasi ganda) $\equiv (p \lor \neg p) \land (p \lor q)$ (distributif) $\equiv T \land (p \lor q) \equiv p \lor q$.</li>
    <li>Sederhanakan: $(p \land q) \lor \neg(p \lor \neg q)$! <strong>Kunci:</strong> $(p \land q) \lor (\neg p \land q) \equiv (p \lor \neg p) \land q \equiv T \land q \equiv q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format ini berfokus pada kejelasan logika manusia; pembuktian mesin berbasis resolusi berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan untuk Bab 13 (pembuktian tanpa tabel) dan Bab 16 (latihan penyetaraan).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggabungkan De Morgan, negasi ganda, dan distributif sekaligus dalam satu baris tanpa penjelasan sehingga sulit dilacak kesalahannya.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Contoh penyederhanaan tiga hingga lima langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada contoh utuh bertingkat yang mengombinasikan implikasi, De Morgan, distributif, dan identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyelesaikan soal penyederhanaan menengah (3-5 langkah) yang melibatkan hingga tiga variabel proposisional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan gabungan hukum untuk mereduksi ekspresi 3 variabel</li>
    <li>Pemanfaatan eliminasi konstanta di tengah rantai untuk memangkas sisa cabang</li>
    <li>Perbandingan dua jalur penyederhanaan berbeda yang berujung pada hasil sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah rumus dapat memiliki lebih dari satu jalur penyederhanaan yang sah; sifat transitif $\equiv$ menjamin seluruh jalur yang valid bermuara pada kelas ekuivalensi yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi titik terlemah (kurung paling dalam atau negasi luar).</li>
    <li>Lakukan penyederhanaan beruntun hingga tak ada lagi variabel redundan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $[p \land (p \to q)] \to q$.<br>1. $[p \land (\neg p \lor q)] \to q$ (hukum implikasi)<br>2. $[(p \land \neg p) \lor (p \land q)] \to q$ (distributif)<br>3. $[F \lor (p \land q)] \to q$ (negasi)<br>4. $(p \land q) \to q$ (identitas)<br>5. $\neg(p \land q) \lor q \equiv (\neg p \lor \neg q) \lor q \equiv \neg p \lor T \equiv T$.</p>
  <ul>
    <li>Sederhanakan: $\neg(p \lor (\neg p \land q))$! <strong>Kunci:</strong> $\neg p \land \neg(\neg p \land q) \equiv \neg p \land (p \lor \neg q) \equiv \neg p \land \neg q$ (juga bisa lewat absorpsi negasi di dalam kurung: $\neg(p \lor q) \equiv \neg p \land \neg q$).</li>
    <li>Sederhanakan: $(p \to q) \lor (q \to p)$! <strong>Kunci:</strong> $(\neg p \lor q) \lor (\neg q \lor p) \equiv (\neg p \lor p) \lor (q \lor \neg q) \equiv T \lor T \equiv T$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas contoh menengah. Pembuktian dua arah untuk target rumus tertentu dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kematangan pembaca memakai seluruh himpunan hukum Bab 2-11 secara fleksibel.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira hanya ada satu jalur langkah tunggal yang 'benar', padahal setiap urutan hukum sah sama nilainya.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil penyederhanaan dengan uji nilai</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada prosedur cepat memeriksa apakah hasil akhir benar-benar ekuivalen dengan soal awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memverifikasi hasil penyederhanaan secara cepat dengan mengevaluasi titik-titik uji kritis pada rumus awal dan rumus akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji satu titik untuk mendeteksi kesalahan lebih awal (prinsip penyangkal Bab 1)</li>
    <li>Memilih titik uji yang membuat hasil akhir bernilai $S$ (misalnya jika hasil akhir $p \land q$, uji saat $p = B, q = S$ dan $p = B, q = B$)</li>
    <li>Keterbatasan uji sampel vs pembuktian penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji titik tidak membuktikan kebenaran mutlak (kecuali seluruh $2^n$ baris diuji), tetapi sangat efektif menangkap kesalahan aljabar yang umum terjadi pada 1-2 valuasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih minimal 2 kombinasi nilai: satu yang membuat hasil akhir $B$, dan satu yang membuat hasil akhir $S$.</li>
    <li>Evaluasi rumus awal asli (bukan langkah tengah) dengan kombinasi nilai yang sama.</li>
    <li>Jika ada ketidakcocokan, periksa balik setiap baris transisi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk memeriksa hasil $\neg(p \lor (\neg p \land q)) \equiv \neg p \land \neg q$, uji $(p, q) = (S, S)$: awal $\neg(S \lor (B \land S)) = \neg S = B$, akhir $B \land B = B$ (cocok). Uji $(p, q) = (S, B)$: awal $\neg(S \lor (B \land B)) = \neg B = S$, akhir $B \land S = S$ (cocok).</p>
  <ul>
    <li>Periksa apakah klaim penyederhanaan $\neg(p \land \neg q) \equiv \neg p \land q$ benar dengan uji titik! <strong>Kunci:</strong> Salah; uji $(p, q) = (B, B)$ memberi awal $\neg(B \land S) = B$, akhir $S \land B = S$.</li>
    <li>Jika hasil penyederhanaan adalah konstanta $T$, valuasi apa saja yang gagal? <strong>Kunci:</strong> Tidak boleh ada satu pun valuasi yang membuat rumus awal bernilai $S$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk jaminan 100% tanpa celah, pembaca wajib memeriksa ketepatan setiap langkah hukum (Bab 13) atau tabel kebenaran lengkap (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Membiasakan audit mandiri yang memangkas tingkat kesalahan sebelum lanjut ke Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menguji hasil akhir terhadap baris tengah (yang mungkin sudah terlanjur salah) alih-alih terhadap rumus awal.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Kriteria bentuk sederhana dan kapan berhenti</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemahaman bahwa kesederhanaan dapat diukur dengan jumlah literal, operator, atau kedalaman kurung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan dua rumus ekuivalen berdasarkan metrik kesederhanaan dan memutuskan kapan penyederhanaan sudah tuntas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik sederhana: (1) jumlah kemunculan literal, (2) jumlah operator biner, (3) kedalaman negasi dan kurung</li>
    <li>Mengapa $p \land (q \lor r)$ lebih sederhana daripada $(p \land q) \lor (p \land r)$ dalam hitungan literal (3 vs 4)</li>
    <li>Kapan bentuk sedikit lebih panjang justru dipilih (misalnya untuk kebutuhan DNF/CNF Buku 07)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya literal suatu rumus adalah banyaknya seluruh kemunculan variabel proposisional (termasuk pengulangan). Rumus disebut paling sederhana terhadap biaya literal apabila tidak ada rumus ekuivalen dengan jumlah literal lebih kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung jumlah literal dan jumlah operator sebelum dan sesudah transformasi.</li>
    <li>Pilih bentuk dengan biaya literal terkecil kecuali soal meminta bentuk khusus (seperti tanpa $\to$ atau DNF).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Antara $(p \land q) \lor (p \land r)$ (4 literal, 3 operator biner) dan $p \land (q \lor r)$ (3 literal, 2 operator biner), bentuk kedua lebih sederhana. Namun dalam Buku 07 ketika diminta bentuk DNF, bentuk pertama yang dipertahankan.</p>
  <ul>
    <li>Bandingkan biaya literal antara $\neg p \lor q$ dan $p \to q$! <strong>Kunci:</strong> Keduanya $2$ literal; $p \to q$ memakai $1$ operator, sedangkan $\neg p \lor q$ memakai $2$ operator ($\neg, \lor$) tanpa panah.</li>
    <li>Manakah yang lebih ringkas secara literal: $\neg(p \lor q)$ atau $\neg p \land \neg q$? <strong>Kunci:</strong> Keduanya $2$ literal; $\neg(p \lor q)$ hanya $1$ negasi sehingga lebih ringkas, namun $\neg p \land \neg q$ bebas negasi kurung (NNF).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 12. Bukti ekuivalensi dua sisi tanpa tabel dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan menuju pemahaman tujuan bentuk normal pada Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Bingung menentukan kapan harus berhenti lalu membolak-balikkan hukum distributif tanpa kemajuan.</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.); Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Membuktikan ekuivalensi tanpa tabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum teknik pembuktian aljabar murni (deret penyetaraan) untuk membuktikan kesetaraan dua rumus besar tanpa membuat tabel kebenaran 2^n baris.</p>

  <details>
  <summary><h3>A. Metode deret penyetaraan dari kiri ke kanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian aljabar $E_{\text{kiri}} \equiv E_1 \equiv \dots \equiv E_{\text{kanan}}$ tanpa memanipulasi kedua ruas sekaligus seperti persamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun bukti ekuivalensi formal dengan memulai dari satu sisi (biasanya yang lebih rumit) dan menurunkannya hingga persis sama dengan sisi lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pembuktian $A \equiv B$ sebaiknya bergerak satu arah dari $A$ ke $B$ (atau dari $B$ ke $A$)</li>
    <li>Alasan memilih sisi yang lebih kompleks sebagai titik berangkat</li>
    <li>Alternatif membuktikan kedua sisi bertemu pada bentuk tengah yang sama $C$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret penyetaraan yang valid adalah barisan transisi $A = E_0 \equiv E_1 \equiv \dots \equiv E_k = B$, di mana berdasarkan sifat transitif $\equiv$, disimpulkan $A \equiv B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih sisi yang memuat lebih banyak operator atau tanda kurung sebagai $E_0$.</li>
    <li>Terapkan satu hukum logika per baris dengan anotasi resmi di samping kanan.</li>
    <li>Berhenti tepat ketika bentuk akhir identik secara sintaksis dengan sisi tujuan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Buktikan $\neg(p \lor (\neg p \land q)) \equiv \neg p \land \neg q$.<br>Ruas kiri: $\neg(p \lor (\neg p \land q))$<br>$\equiv \neg p \land \neg(\neg p \land q)$ (De Morgan kedua)<br>$\equiv \neg p \land (\neg\neg p \lor \neg q)$ (De Morgan pertama)<br>$\equiv \neg p \land (p \lor \neg q)$ (negasi ganda)<br>$\equiv (\neg p \land p) \lor (\neg p \land \neg q)$ (distributif)<br>$\equiv F \lor (\neg p \land \neg q)$ (hukum negasi)<br>$\equiv \neg p \land \neg q$ (identitas disjungsi) = Ruas kanan.</p>
  <ul>
    <li>Buktikan tanpa tabel bahwa $(p \to r) \land (q \to r) \equiv (p \lor q) \to r$! <strong>Kunci:</strong> $(\neg p \lor r) \land (\neg q \lor r) \equiv (\neg p \land \neg q) \lor r \equiv \neg(p \lor q) \lor r \equiv (p \lor q) \to r$.</li>
    <li>Mengapa membuktikan 5 variabel lebih efisien dengan deret penyetaraan dibanding tabel kebenaran? <strong>Kunci:</strong> Karena tabel kebenaran memerlukan $2^5 = 32$ baris, sedangkan deret penyetaraan sering tuntas dalam 4-6 baris.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembuktian ekuivalensi aljabar. Metode deduksi alami atau tabel semantik (<em>tableaux</em>) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengangkat keterampilan penyederhanaan Bab 12 menjadi format pembuktian formal setara standar buku teks universitas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menuliskan kesimpulan akhir yang diinginkan sebagai baris pertama lalu menganggap terbukti (<em>begging the question</em>).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>B. Contoh pembuktian klasik dengan De Morgan dan implikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian identitas logika klasik seperti $(p \land q) \to r \equiv (p \to r) \lor (q \to r)$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan rangkaian ekuivalensi terkenal yang melibatkan kombinasi implikasi, De Morgan, dan distributif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti $(p \to q) \lor (p \to r) \equiv p \to (q \lor r)$</li>
    <li>Bukti $(p \to q) \land (p \to r) \equiv p \to (q \land r)$</li>
    <li>Bukti $(p \land q) \to r \equiv p \to (q \to r)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas distribusi implikasi menunjukkan bagaimana tanda $\to$ berinteraksi dengan $\land$ dan $\lor$ di premis maupun konklusi tanpa kehilangan nilai kebenaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ganti semua $\to$ dengan $\neg(\text{premis}) \lor \text{konklusi}$.</li>
    <li>Gunakan asosiatif, komutatif, distributif, dan De Morgan untuk menyusun ulang.</li>
    <li>Kembalikan bentuk akhir ke notasi $\to$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Buktikan $p \to (q \land r) \equiv (p \to q) \land (p \to r)$.<br>1. $\neg p \lor (q \land r)$ (hukum implikasi)<br>2. $(\neg p \lor q) \land (\neg p \lor r)$ (distributif kedua)<br>3. $(p \to q) \land (p \to r)$ (hukum implikasi).</p>
  <ul>
    <li>Buktikan tanpa tabel bahwa $p \to (q \lor r) \equiv (p \to q) \lor (p \to r)$! <strong>Kunci:</strong> $\neg p \lor (q \lor r) \equiv (\neg p \lor \neg p) \lor (q \lor r) \equiv (\neg p \lor q) \lor (\neg p \lor r) \equiv (p \to q) \lor (p \to r)$.</li>
    <li>Buktikan bahwa $\neg(p \to q) \to \neg p$ adalah tautologi ($T$)! <strong>Kunci:</strong> $\neg(p \land \neg q) \lor \neg p \equiv (\neg p \lor q) \lor \neg p \equiv \neg p \lor q$ (tunggu: uji $p = B, q = S$: $\neg(B \to S) \to \neg B = B \to S = S$! Maka bukan tautologi ,  pembuktian aljabar berhasil menangkap kesalahan klaim!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada bukti aljabar proposisional. Penerapan ke pembuktian teorema matematika dibahas pada rumpun 03. Pembuktian Matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kemampuan pembuktian aljabar lengkap dari Bab 2-11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $(p \to q) \land (q \to r) \equiv p \to r$ (salah: itu adalah implikasi satu arah silogisme hipotetis, bukan ekuivalensi dua arah!).</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa validitas setiap transisi baris</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada audit baris-demi-baris bukti aljabar agar tidak menyelipkan lompatan tidak sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengaudit bukti aljabar milik orang lain untuk menemukan baris pertama yang cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kecocokan pola hukum terhadap baris sebelum dan sesudah</li>
    <li>Mendeteksi kesalahan klasik: salah tanda De Morgan, salah kurung, salah nama hukum</li>
    <li>Menuliskan alasan penolakan yang presisi pada baris cacat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bukti aljabar dinyatakan gugur apabila terdapat setidaknya satu pasangan baris berurutan $E_i$ dan $E_{i+1}$ sehingga $E_i \not\equiv E_{i+1}$, sekalipun $E_0$ dan $E_k$ kebetulan ekuivalen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa tiap pasangan baris $(E_i, E_{i+1})$ secara terisolasi.</li>
    <li>Tanyakan: hukum mana yang dipakai? Apakah bentuk kiri dan kanannya persis cocok?</li>
    <li>Jika ada keraguan, uji kedua baris dengan satu valuasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Audit bukti:<br>Baris 1: $\neg(p \land (q \lor r))$<br>Baris 2: $\neg p \lor \neg(q \lor r)$ (De Morgan pertama) [SAH]<br>Baris 3: $\neg p \lor (\neg q \lor \neg r)$ (De Morgan kedua) [CACAT: seharusnya $\neg q \land \neg r$].</p>
  <ul>
    <li>Temukan kesalahan pada baris transisi: $(p \lor q) \land r \equiv p \lor (q \land r)$ dengan alasan 'hukum asosiatif'! <strong>Kunci:</strong> Cacat; operator berbeda ($\lor$ dan $\land$) sehingga hukum asosiatif tidak berlaku.</li>
    <li>Mengapa sebuah bukti yang baris akhirnya benar tetapi memiliki satu baris tengah yang salah tetap dinyatakan tidak sah? <strong>Kunci:</strong> Karena bukti logika menuntut kebenaran setiap langkah deduksi tanpa mengandalkan keberuntungan saling meniadakan kesalahan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas audit bukti ekuivalensi. Evaluasi validitas argumen premis-konklusi dibahas pada rumpun 02.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan standar ketat seperti auditor AI dalam memeriksa setiap langkah simbolik.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya membaca baris pertama dan baris terakhir tanpa memeriksa keabsahan setiap panah transisi di tengah.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Menulis kesimpulan dan membuktikan tautologi/kontradiksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian aljabar bahwa suatu rumus adalah tautologi ($\equiv T$) atau kontradiksi ($\equiv F$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu merumuskan kalimat penutup bukti secara formal serta membuktikan status tautologi atau kontradiksi tanpa tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan $E \equiv T$ berarti $E$ tautologi; $E \equiv F$ berarti $E$ kontradiksi</li>
    <li>Contoh pembuktian hukum kontraposisi dan modus ponens sebagai tautologi</li>
    <li>Gaya penulisan kesimpulan formal dalam bahasa Indonesia baku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah rumus $E$ merupakan tautologi jika dan hanya jika $E \equiv T$, dan merupakan kontradiksi jika dan hanya jika $E \equiv F$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan deret penyetaraan untuk mereduksi $E$ hingga muncul konstanta $T$ atau $F$.</li>
    <li>Tutup bukti dengan pernyataan tegas: 'Jadi, ... terbukti ekuivalen dengan $T$ (tautologi).'</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Buktikan bahwa $(p \land (p \to q)) \to q$ adalah tautologi.<br>1. $\neg(p \land (\neg p \lor q)) \lor q$ (hukum implikasi, dua kali)<br>2. $\neg((p \land \neg p) \lor (p \land q)) \lor q$ (distributif)<br>3. $\neg(F \lor (p \land q)) \lor q \equiv \neg(p \land q) \lor q$ (negasi & identitas)<br>4. $(\neg p \lor \neg q) \lor q \equiv \neg p \lor (\neg q \lor q) \equiv \neg p \lor T \equiv T$ (De Morgan, asosiatif, negasi, dominasi).<br>Kesimpulan: rumus tersebut adalah tautologi.</p>
  <ul>
    <li>Buktikan tanpa tabel bahwa $(p \land \neg q) \land (p \to q)$ adalah kontradiksi ($\equiv F$)! <strong>Kunci:</strong> $(p \land \neg q) \land (\neg p \lor q) \equiv (p \land \neg q) \land \neg(p \land \neg q) \equiv F$ (De Morgan & hukum kontradiksi).</li>
    <li>Tutup bukti untuk $p \to (q \to p)$ hingga diperoleh $T$! <strong>Kunci:</strong> $\neg p \lor (\neg q \lor p) \equiv (\neg p \lor p) \lor \neg q \equiv T \lor \neg q \equiv T$; terbukti tautologi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengujian keterpenuhan (SAT) untuk rumus yang tidak selalu $T$ atau $F$ merupakan topik Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan klasifikasi tautologi/kontradiksi Buku 05 dengan metode aljabar murni Buku 06.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berhenti di $\neg p \lor T$ tanpa menutup dengan hukum dominasi $\equiv T$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

  <details>
  <summary><h3>E. Strategi dua arah bertemu di tengah (meet-in-the-middle)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian dua rumus rumit $A \equiv B$ dengan menyederhanakan masing-masing ke satu bentuk antara yang sama $C$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan strategi dua arah yang sah ($A \equiv \dots \equiv C$ dan $B \equiv \dots \equiv C$) lalu menggabungkannya lewat sifat simetris dan transitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan strategi bertemu di tengah lebih mudah daripada satu arah</li>
    <li>Pemisahan paragraf bukti untuk Ruas Kiri dan Ruas Kanan agar tidak mencampur keduanya</li>
    <li>Penyatuan kesimpulan: karena $A \equiv C$ dan $B \equiv C$, maka $A \equiv B$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila terbukti $A \equiv C$ dan $B \equiv C$, maka sifat simetris memberi $C \equiv B$ dan sifat transitif menyimpulkan $A \equiv B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sederhanakan ruas kiri $A$ secara terpisah hingga memperoleh bentuk sederhana $C$.</li>
    <li>Sederhanakan ruas kanan $B$ secara terpisah hingga memperoleh bentuk $C$ yang sama persis.</li>
    <li>Tulis kalimat penutup yang merujuk sifat transitif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Buktikan $\neg(p \to q) \lor (\neg p \land q) \equiv (p \lor q) \land (\neg p \lor \neg q)$.<br>Ruas kiri: $(p \land \neg q) \lor (\neg p \land q)$.<br>Ruas kanan: $(p \land \neg p) \lor (p \land \neg q) \lor (q \land \neg p) \lor (q \land \neg q) \equiv (p \land \neg q) \lor (\neg p \land q)$.<br>Karena keduanya ekuivalen dengan $(p \land \neg q) \lor (\neg p \land q)$, maka terbukti ruas kiri $\equiv$ ruas kanan.</p>
  <ul>
    <li>Gunakan strategi bertemu di tengah untuk membuktikan $\neg(p \land q) \lor (p \land \neg q) \equiv \neg(p \land q)$! <strong>Kunci:</strong> Ruas kiri: $(\neg p \lor \neg q) \lor (p \land \neg q) \equiv \neg p \lor (\neg q \lor (p \land \neg q)) \equiv \neg p \lor \neg q$ (absorpsi). Ruas kanan: $\neg p \lor \neg q$ (De Morgan). Keduanya bertemu di $\neg p \lor \neg q$.</li>
    <li>Apa kesalahan yang dihindari dengan memisahkan pengerjaan ruas kiri dan ruas kanan? <strong>Kunci:</strong> Menghindari anggapan melingkar bahwa $A \equiv B$ sudah benar sebelum dibuktikan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 13. Aplikasi penyederhanaan logika ke dunia fisik (rangkaian sakelar) dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penguasaan pembuktian aljabar murni di Buku 06.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan kedua sisi secara bersamaan lalu memodifikasi keduanya tanpa alasan sifat ekuivalensi yang jelas.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Penerapan penyederhanaan pada rangkaian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan ekuivalensi logis dan Hukum De Morgan dengan rangkaian sakelar listrik seri-paralel serta penghematan komponen.</p>

  <details>
  <summary><h3>A. Lambang logika sebagai sakelar listrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus memodelkan sakelar seri sebagai konjungsi dan sakelar paralel sebagai disjungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memetakan keadaan sakelar tertutup/terbuka ke nilai benar/salah serta susunan seri-paralel ke rumus logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi sakelar tertutup = $B$ ($1$), terbuka = $S$ ($0$)</li>
    <li>Rangkaian seri dimodelkan oleh konjungsi ($p \land q$)</li>
    <li>Rangkaian paralel dimodelkan oleh disjungsi ($p \lor q$) dan sakelar komplementer oleh negasi ($\neg p$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rangkaian sakelar dua-keadaan (Shannon, 1938), lampu menyala ($B$) untuk susunan seri $p \land q$ hanya bila kedua sakelar tertutup, dan menyala untuk susunan paralel $p \lor q$ bila minimal satu sakelar tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi setiap sakelar dengan variabel huruf ($p, q, r$) dan sakelar berkait berlawanan dengan $\neg p$.</li>
    <li>Hubungkan blok seri dengan $\land$ dan blok paralel dengan $\lor$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rangkaian yang terdiri atas sakelar $p$ terpasang seri dengan blok paralel $(q \text{ atau } r)$ dimodelkan sebagai $p \land (q \lor r)$. Lampu akan menyala jika $p$ tertutup sekaligus minimal salah satu dari $q$ atau $r$ tertutup.</p>
  <ul>
    <li>Tuliskan rumus logika untuk rangkaian paralel yang berisi cabang atas (sakelar $p$ seri $\neg q$) dan cabang bawah (sakelar $q$)! <strong>Kunci:</strong> $(p \land \neg q) \lor q$.</li>
    <li>Kapan rangkaian $p \land \neg p$ menghantarkan arus? <strong>Kunci:</strong> Tidak pernah ($F$), karena satu sakelar tertutup selalu berpasangan dengan sakelar pasangannya yang terbuka.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada model logika sakelar ideal tanpa hambatan listrik, tegangan, atau analisis arus nyata (yang menjadi cakupan Bidang 04 Kelistrikan).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 14 dengan aplikasi langsung aljabar Boolean ke desain rangkaian sakelar.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar memodelkan rangkaian paralel sebagai konjungsi ($\land$) dan rangkaian seri sebagai disjungsi ($\lor$).</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Contoh rangkaian dua sakelar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan rangkaian lampu tangga atau kontrol dua sakelar menggunakan hukum ekuivalensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menganalisis rangkaian dua sakelar sederhana dan membuktikan ekuivalensi fungsinya dengan bentuk yang lebih hemat sakelar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis rangkaian $(p \land q) \lor (p \land \neg q)$ menjadi satu sakelar $p$</li>
    <li>Analisis rangkaian $(p \land \neg q) \lor q$ menjadi paralel $p \lor q$</li>
    <li>Penggunaan Hukum De Morgan untuk membalik jenis sakelar menjadi gerbang NAND/NOR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua rangkaian sakelar dikatakan ekuivalen apabila lampu menyala pada kombinasi keadaan sakelar input yang persis sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun ekspresi logika dari diagram rangkaian awal.</li>
    <li>Sederhanakan dengan hukum distributif, absorpsi, negasi, atau De Morgan.</li>
    <li>Hitung jumlah sakelar yang dihemat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rangkaian awal berbentuk $(p \land \neg q) \lor q$ memakai $3$ sakelar. Dengan distributif kedua: $(p \lor q) \land (\neg q \lor q) \equiv (p \lor q) \land T \equiv p \lor q$, cukup memakai $2$ sakelar paralel ($p$ dan $q$).</p>
  <ul>
    <li>Sederhanakan rangkaian $(p \land q) \lor (p \land \neg q)$ dan sebutkan berapa sakelar yang dihemat! <strong>Kunci:</strong> $p \land (q \lor \neg q) \equiv p$; menghemat $3$ sakelar (dari $4$ menjadi $1$).</li>
    <li>Rangkaian awal berupa $p \lor (p \land q)$. Berapa jumlah sakelar minimum yang ekuivalen? <strong>Kunci:</strong> $1$ sakelar ($p$, berdasarkan hukum absorpsi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rangkaian dua variabel. Analisis rangkaian gerbang digital NAND/NOR lebih lanjut menjadi jembatan ke Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan dampak ekonomis nyata dari hukum distributif dan absorpsi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira rangkaian $(p \land \neg q) \lor q$ membutuhkan sakelar $\neg q$ padahal bisa disederhanakan tanpa $\neg q$.</li>
  </ul>

  <p><strong>Sumber:</strong> Munir, R. (2016). Matematika Diskrit; Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan rangkaian seri-paralel tiga sakelar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan blok seri-paralel bertingkat memakai hukum distributif dan absorpsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memodelkan dan menyederhanakan rangkaian bertingkat tiga variabel untuk mengurangi biaya komponen dan titik kegagalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan cabang seri-paralel 3 variabel ($p, q, r$)</li>
    <li>Penerapan distributif untuk mengeluarkan faktor sakelar bersama</li>
    <li>Penggabungan cabang paralel identik melalui hukum idempoten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan jumlah literal pada ekspresi logika berbanding lurus dengan pengurangan jumlah kontak sakelar pada rangkaian seri-paralel murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tuliskan rumus logika setiap cabang dari kiri ke kanan.</li>
    <li>Faktorkan sakelar yang muncul pada beberapa cabang.</li>
    <li>Eliminasi pasangan $x \land \neg x$ (putus permanen) dan $x \lor \neg x$ (tersambung permanen).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rangkaian $[(p \land q) \lor (p \land r)] \lor (p \land q \land r)$ memiliki 7 kontak sakelar. Dengan absorpsi, $(p \land q \land r)$ terserap oleh $(p \land q)$ menjadi $(p \land q) \lor (p \land r)$. Dengan pemfaktoran distributif, menjadi $p \land (q \lor r)$ yang hanya memerlukan $3$ kontak sakelar.</p>
  <ul>
    <li>Sederhanakan rangkaian $p \land [(p \lor q) \land (p \lor r)]$! <strong>Kunci:</strong> $p$ (dua kali hukum absorpsi; dari 5 kontak menjadi 1 kontak).</li>
    <li>Sederhanakan rangkaian $(p \land q) \lor (p \land \neg q \land r)$! <strong>Kunci:</strong> $p \land (q \lor (\neg q \land r)) \equiv p \land (q \lor r)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perancangan rangkaian kombinasional kompleks dengan minimisasi peta Karnaugh dibahas pada Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penerapan gabungan distributif, absorpsi, dan idempoten pada konteks rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membuang cabang $(p \land \neg p)$ tetapi menggantinya dengan $T$ (sambungan langsung) alih-alih $F$ (putus).</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.).</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi tabel keadaan sakelar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pengujian seluruh kombinasi buka-tutup sakelar sebelum dan sesudah penyederhanaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memverifikasi rangkaian hasil penyederhanaan dengan mencocokkan status nyala lampu terhadap rangkaian awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan tabel keadaan sakelar ($1$/tertutup dan $0$/terbuka)</li>
    <li>Pengecekan titik-titik uji ekstrem (semua sakelar terbuka, semua tertutup)</li>
    <li>Menjamin tidak ada perubahan fungsi keselamatan pada rangkaian kontrol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian hasil penyederhanaan sah dipasang menggantikan rangkaian awal hanya apabila kolom keluaran keduanya identik untuk semua $2^n$ kombinasi keadaan sakelar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih kombinasi input yang membuat rangkaian awal menyala dan padam.</li>
    <li>Cocokkan status keluaran rangkaian hasil penyederhanaan.</li>
    <li>Lengkapi seluruh tabel $2^n$ baris untuk rangkaian keselamatan kritis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada rangkaian $p \land (q \lor r)$ vs $(p \land q) \lor (p \land r)$, jika $p = 0$ (terbuka), kedua rangkaian padam apa pun posisi $q$ dan $r$. Jika $p = 1$, kedua rangkaian hanya menyala saat $q = 1$ atau $r = 1$.</p>
  <ul>
    <li>Uji apakah rangkaian $(p \land q) \lor (\neg p \land q)$ selalu menyala jika $q = 1$ dan padam jika $q = 0$! <strong>Kunci:</strong> Ya, karena $(p \lor \neg p) \land q \equiv T \land q \equiv q$.</li>
    <li>Pada rangkaian 3 sakelar $p \lor (q \land r)$, berapa dari 8 kombinasi sakelar yang membuat lampu menyala? <strong>Kunci:</strong> $5$ kombinasi (4 kombinasi saat $p=1$, ditambah 1 kombinasi saat $p=0, q=1, r=1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengujian kelistrikan fisik seperti arus bocor atau pantulan sakelar (<em>debouncing</em>) tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan standar verifikasi fungsional dalam penerapan rekayasa logika.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan pengujian kombinasi saat salah satu sakelar utama berada pada posisi terbuka ($0$).</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

  <details>
  <summary><h3>E. Hukum De Morgan dan kesetaraan gerbang NAND serta NOR</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada bagaimana Hukum De Morgan mengubah gerbang logika OR ber-negasi menjadi AND ber-negasi input.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca kesetaraan simbol gerbang logika berdasarkan kedua Hukum De Morgan sebagai dasar optimasi rangkaian digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerbang NAND: $\neg(p \land q) \equiv \neg p \lor \neg q$ (gerbang OR dengan input terbalik)</li>
    <li>Gerbang NOR: $\neg(p \lor q) \equiv \neg p \land \neg q$ (gerbang AND dengan input terbalik)</li>
    <li>Contoh penerapan 'pushing the bubble' dalam desain sirkuit digital</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam diagram gerbang digital, mendorong bulatan negasi (inverter) melewati gerbang AND mengubahnya menjadi OR (dan sebaliknya), sesuai langsung dengan Hukum De Morgan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ganti gerbang NAND dengan gerbang OR ber-inverter di setiap masukan.</li>
    <li>Ganti gerbang NOR dengan gerbang AND ber-inverter di setiap masukan.</li>
    <li>Hapus sepasang inverter yang bertemu langsung pada satu kawat (hukum negasi ganda).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dua gerbang NAND yang masukannya masing-masing adalah $\neg p$ dan $\neg q$ membentuk $\neg(\neg p \land \neg q)$. Berdasarkan De Morgan pertama dan negasi ganda, ini ekuivalen dengan $p \lor q$ (satu gerbang OR biasa).</p>
  <ul>
    <li>Sederhanakan $\neg(\neg p \lor \neg q)$ ke satu gerbang dasar! <strong>Kunci:</strong> $p \land q$ (satu gerbang AND).</li>
    <li>Manakah gerbang yang ekuivalen dengan gerbang NOR? <strong>Kunci:</strong> Gerbang AND dengan kedua input diinversi ($\neg p \land \neg q$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat kelengkapan fungsional penuh NAND/NOR dibahas ringkas pada Bab 19 dan diterapkan di Bidang 04 serta Bidang 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan jembatan menuju prinsip dualitas dan reduksi perangkai pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mendorong bulatan negasi melewati gerbang tetapi lupa menukar bentuk gerbang AND menjadi OR.</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan umum ekuivalensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kekeliruan paling sering muncul dalam manipulasi aljabar logika beserta contoh penyangkal dan teknik pencegahannya.</p>

  <details>
  <summary><h3>A. Membalik atau melupakan perubahan operator pada De Morgan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada diagnosis salah tulis $\neg(p \land q) \equiv \neg p \land \neg q$ dan $\neg(p \lor q) \equiv \neg p \lor \neg q$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengenali dan memperbaiki kesalahan lupa membalik operator saat menerapkan Hukum De Morgan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa analogi distribusi minus aljabar $-(a+b)=-a-b$ menyesatkan jika operator tidak diubah</li>
    <li>Contoh penyangkal untuk kedua kesalahan umum De Morgan</li>
    <li>Kebiasaan 'flip operator, negate each part'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan menuntut dua tindakan serentak: (1) menegasikan setiap komponen langsung, dan (2) membalik operator $\land \leftrightarrow \lor$. Mengabaikan salah satunya merusak ekuivalensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa tanda $\land$ dan $\lor$ di sebelum dan sesudah $\neg$ masuk ke kurung.</li>
    <li>Pastikan tidak ada operator yang tetap sama setelah negasi didorong masuk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kesalahan: $\neg(p \land (q \lor r)) \equiv \neg p \land \neg(q \lor r)$ (lupa mengubah $\land$ menjadi $\lor$). Perbaikan: $\neg p \lor \neg(q \lor r) \equiv \neg p \lor (\neg q \land \neg r)$.</p>
  <ul>
    <li>Buktikan salahnya klaim $\neg(p \lor q) \equiv \neg p \lor \neg q$ dengan satu valuasi! <strong>Kunci:</strong> $(p, q) = (B, S)$ memberi kiri $S$ dan kanan $B$.</li>
    <li>Perbaiki: $\neg(\neg p \land \neg q) \equiv p \land q$! <strong>Kunci:</strong> Seharusnya $p \lor q$ (operator $\land$ wajib berubah menjadi $\lor$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini khusus membahas kesalahan De Morgan. Kesalahan tanda kurung dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 8 dan Bab 9 sebagai daftar periksa pencegahan galat.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membagi negasi hanya ke variabel pertama di dalam kurung, misalnya $\neg(p \land q) \equiv \neg p \lor q$.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic.</p>

  </details>

  <details>
  <summary><h3>B. Mengabaikan tanda kurung dan prioritas operator</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kesalahan urutan pengerjaan akibat menghapus tanda kurung secara ceroboh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjaga prioritas operator ($
eg > \land > \lor > 	o > \leftrightarrow$) dan mencegah perubahan makna saat menyederhanakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hierarki prioritas baku perangkai logika</li>
    <li>Mengapa $p \lor q \land r$ dibaca $p \lor (q \land r)$, bukan $(p \lor q) \land r$</li>
    <li>Bahaya menghapus tanda kurung saat mengganti sub-rumus dengan hasil De Morgan atau implikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan prioritas standar (dari terkuat ke terlemah) adalah: $\neg$, lalu $\land$, lalu $\lor$, lalu $\to$, lalu $\leftrightarrow$. Tanda kurung selalu mengesampingkan prioritas tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Setiap kali mengganti $A$ dengan rumus majemuk $B$, bungkus $B$ dalam tanda kurung terlebih dahulu.</li>
    <li>Hapus tanda kurung hanya jika dijamin aman oleh prioritas baku atau hukum asosiatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat mengganti $q$ dengan $r \lor s$ di dalam $p \land q$, jika kurung diabaikan menjadi $p \land r \lor s$, maknanya berubah menjadi $(p \land r) \lor s$. Bentuk yang benar adalah $p \land (r \lor s)$.</p>
  <ul>
    <li>Tambahkan tanda kurung sesuai prioritas baku pada rumus $\neg p \lor q \land r \to s$! <strong>Kunci:</strong> $(((\neg p) \lor (q \land r)) \to s)$.</li>
    <li>Berikan valuasi penyangkal bahwa $(p \lor q) \land r \not\equiv p \lor (q \land r)$! <strong>Kunci:</strong> $p = B, q = S, r = S$: kiri $= S$, kanan $= B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konvensi prioritas dapat sedikit berbeda pada beberapa bahasa pemrograman tertentu; subbab ini memakai konvensi matematika standar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin sintaksis untuk semua manipulasi aljabar di Bab 16-18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap operator $\land$ dan $\lor$ memiliki prioritas sama sehingga dibaca murni dari kiri ke kanan.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Lupa menghapus atau menyalahgunakan negasi ganda</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kesalahan meninggalkan $\neg\neg p$ atau mencoret negasi yang bukan pasangan langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mendeteksi sisa negasi ganda yang belum dibersihkan serta menghindari pencoretan negasi lintas operator biner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan mencoret $\neg(\neg p \lor q)$ menjadi $p \lor q$</li>
    <li>Kesalahan menghitung paritas tiga negasi berturut-turut ($\neg\neg\neg p$)</li>
    <li>Pembersihan rapi hasil substitusi implikasi dengan premis negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan negasi hanya boleh dihapus apabila tidak ada operator biner di antara keduanya yang tidak ikut dilingkupi secara identik oleh kedua negasi tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa objek yang tepat berada di kanan tanda $\neg$ luar dan di kanan tanda $\neg$ dalam.</li>
    <li>Hanya hapus pasangan $\neg\neg$ yang memayungi sub-rumus identik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $\neg(\neg p \to q)$: ubah dulu $\neg p \to q$ menjadi $\neg(\neg p) \lor q \equiv p \lor q$, sehingga rumus menjadi $\neg(p \lor q) \equiv \neg p \land \neg q$. Mencoret langsung dua negasi di awal menjadi $p \to q$ adalah salah total.</p>
  <ul>
    <li>Perbaiki kesalahan: $\neg(\neg p \to q) \equiv p \to q$! <strong>Kunci:</strong> Seharusnya $\neg(p \lor q) \equiv \neg p \land \neg q$ (uji $p = B, q = B$: awal $\neg(S \to B) = S$, akhir $S \land S = S$, sedangkan $p \to q = B$).</li>
    <li>Sederhanakan $\neg\neg\neg(\neg p)$! <strong>Kunci:</strong> $p$ (total 4 negasi pada $p$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kesalahan negasi ganda dalam penyederhanaan. Teori involusi formal ada di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 4 dengan audit bukti Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira tanda negasi luar di depan kurung hanya bekerja pada atom pertama di dalam kurung.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa perbaikan kesalahan aljabar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada protokol 4 langkah untuk mendeteksi dan memperbaiki kesalahan dalam solusi ekuivalensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menerapkan daftar periksa sistematis untuk mengoreksi bukti penyetaraan yang gagal atau mencurigakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Uji titik cepat antara soal awal dan hasil akhir</li>
    <li>Langkah 2: Pencarian biner lokasi kesalahan (uji titik pada baris tengah bukti)</li>
    <li>Langkah 3: Verifikasi kecocokan pola hukum pada transisi bermasalah</li>
    <li>Langkah 4: Tulis ulang dengan satu hukum per baris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teknik pencarian biner pada bukti panjang menemukan baris pertama yang menyimpang hanya dengan beberapa kali evaluasi titik uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji valuasi penyangkal pada baris pertengahan $E_{k/2}$.</li>
    <li>Jika $E_{k/2}$ masih cocok dengan $E_0$, kesalahan ada di paruh kedua; jika tidak, kesalahan ada di paruh pertama.</li>
    <li>Ulangi hingga menemukan tepat sepasang baris $(E_i, E_{i+1})$ yang melanggar hukum.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diberikan bukti 4 baris dari $E_0$ ke $E_4$ yang gagal saat $(p, q) = (B, S)$ (di mana $E_0 = S$ tetapi $E_4 = B$). Uji baris tengah $E_2$: jika $E_2 = S$, maka kesalahan pasti berada pada langkah $E_2 \to E_3$ atau $E_3 \to E_4$.</p>
  <ul>
    <li>Mengapa uji valuasi pada baris tengah efektif untuk mengaudit bukti panjang? <strong>Kunci:</strong> Karena setiap satu kali uji langsung memangkas separuh ruang pencarian baris cacat.</li>
    <li>Jika suatu baris menyimpang dari baris sebelumnya, bolehkah bagian bawahnya dipertahankan tanpa dihitung ulang? <strong>Kunci:</strong> Tidak boleh; seluruh baris setelah baris cacat wajib diturunkan ulang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas audit manual bukti ekuivalensi proposisional.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan verifikasi Bab 12 dan Bab 13 sebelum mengerjakan kumpulan latihan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menghapus seluruh halaman bukti ketika terjadi satu kesalahan kecil di akhir langkah.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Salah mengira implikasi satu arah sebagai ekuivalensi</h3></summary>

  <p><strong>Catatan:</strong> Fokus membedakan aturan inferensi (satu arah $\Rightarrow$) dari hukum ekuivalensi (dua arah $\equiv$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan konsekuensi logis satu arah seperti $p \land q \Rightarrow p$ dari penyetaraan dua arah seperti $p \land (p \lor q) \equiv p$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $p \land q \to p$ tautologi tetapi $p \land q \not\equiv p$</li>
    <li>Mengapa $p \to p \lor q$ tautologi tetapi $p \not\equiv p \lor q$</li>
    <li>Perbedaan antara penggantian dalam ekuivalensi dengan penurunan kesimpulan argumen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua rumus hanya ekuivalen ($A \equiv B$) apabila $A \to B$ <em>dan</em> $B \to A$ keduanya tautologi. Jika hanya satu arah yang tautologi, kita hanya memiliki implikasi logis ($A \Rightarrow B$), bukan ekuivalensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk membantah klaim ekuivalensi dari aturan inferensi, cari valuasi yang membuat sisi yang lebih lemah bernilai $B$ dan sisi yang lebih kuat bernilai $S$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Benar bahwa $(p \land q) \to p$ selalu benar (simplifikasi). Namun $(p \land q) \not\equiv p$: pada $p = B, q = S$, nilai $p = B$ tetapi $p \land q = S$.</p>
  <ul>
    <li>Apakah $p \equiv p \lor q$? Berikan alasannya! <strong>Kunci:</strong> Tidak; saat $p = S, q = B$, nilai $p = S$ sedangkan $p \lor q = B$ (hanya berlaku satu arah $p \Rightarrow p \lor q$).</li>
    <li>Sebutkan dua syarat tautologi agar $A \equiv B$ berlaku! <strong>Kunci:</strong> $A \to B$ adalah tautologi sekaligus $B \to A$ adalah tautologi (yaitu $A \leftrightarrow B$ tautologi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan aturan inferensi satu arah secara menyeluruh berada pada rumpun 02. Logika Predikat dan Inferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan memperjelas batas tegas antara ekuivalensi Buku 06 dan inferensi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengganti $p \land q$ dengan $p$ di dalam rumus karena ingat aturan 'dari $p$ dan $q$ dapat disimpulkan $p$'.</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan penyetaraan terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan berjenjang mulai dari satu hukum, dua hukum, tiga hukum atau lebih, beserta pembahasan lengkap dan latihan mandiri.</p>

  <details>
  <summary><h3>A. Latihan satu hukum</h3></summary>

  <p><strong>Catatan:</strong> Fokus membangun refleks pengenalan hukum tunggal dari Bab 2-11.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu langsung mengenali dan mengeksekusi transformasi satu hukum tanpa ragu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi cepat hukum identitas, dominasi, negasi, idempoten, negasi ganda, komutatif, asosiatif, distributif, De Morgan, absorpsi, dan implikasi</li>
    <li>Latihan dua arah (maju dan mundur) untuk tiap hukum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan satu hukum secara refleks merupakan prasyarat agar perhatian dapat difokuskan pada strategi saat menyelesaikan ekspresi majemuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Baca struktur utama ekspresi.</li>
    <li>Sebutkan tepat satu nama hukum.</li>
    <li>Tulis hasil transformasinya tanpa melompat ke langkah kedua.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> (1) $p \lor (p \land q) \equiv p$ (absorpsi); (2) $\neg(p \lor q) \equiv \neg p \land \neg q$ (De Morgan kedua); (3) $p \to q \equiv \neg p \lor q$ (hukum implikasi); (4) $p \land F \equiv F$ (dominasi).</p>
  <ul>
    <li>Sebutkan hasil dan nama hukumnya untuk: (a) $\neg(\neg r)$, (b) $(a \lor b) \lor (a \lor b)$, (c) $x \land (x \lor y)$, (d) $m \lor T$! <strong>Kunci:</strong> (a) $r$ (negasi ganda), (b) $a \lor b$ (idempoten), (c) $x$ (absorpsi), (d) $T$ (dominasi).</li>
    <li>Tulis hasil satu langkah dari $\neg(a \land b)$! <strong>Kunci:</strong> $\neg a \lor \neg b$ (De Morgan pertama).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan pada subbab ini dibatasi tepat satu langkah transformasi.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 16 sebelum tingkat kesulitan dinaikkan ke dua dan tiga hukum.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggabungkan dua hukum sekaligus pada soal yang dirancang melatih pemisahan hukum tunggal.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>B. Latihan dua hukum berurutan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kombinasi dua langkah seperti De Morgan + negasi ganda atau implikasi + De Morgan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu merangkai dua hukum ekuivalensi secara berurutan dengan pencatatan alasan yang rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan hukum tersering: implikasi + De Morgan, De Morgan + negasi ganda, distributif + negasi, asosiatif + idempoten</li>
    <li>Pengenalan urutan yang paling pendek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi dua hukum merupakan batu bata penyusun utama bagi seluruh penyederhanaan majemuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Eksekusi hukum pertama pada baris 1.</li>
    <li>Eksekusi hukum kedua pada baris 2 dan cantumkan namanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $\neg(p \to \neg q)$.<br>1. $\neg(\neg p \lor \neg q)$ (hukum implikasi)<br>2. $\neg\neg p \land \neg\neg q \equiv p \land q$ (De Morgan kedua & negasi ganda).</p>
  <ul>
    <li>Sederhanakan dalam dua langkah utama: $(p \land q) \lor (q \land p)$! <strong>Kunci:</strong> $(p \land q) \lor (p \land q)$ (komutatif) $\equiv p \land q$ (idempoten).</li>
    <li>Sederhanakan: $\neg(p \lor \neg p)$! <strong>Kunci:</strong> $\neg T$ (hukum negasi) $\equiv F$ (negasi konstanta).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya mencakup dua hukum utama; soal 3+ langkah dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kompleksitas bertahap dari subbab A ke subbab C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjalankan hukum kedua terlebih dahulu padahal polanya belum siap (misalnya memakai negasi ganda sebelum menghilangkan panah).</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Latihan tiga hukum atau lebih</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyederhanaan ekspresi bertingkat 3-5 langkah tanpa bantuan petunjuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memilih urutan tiga hukum atau lebih secara mandiri untuk menyederhanakan ekspresi kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal tiga variabel dengan kombinasi $\to$, $\neg$, $\land$, $\lor$</li>
    <li>Reduksi rumus yang ternyata tautologi atau kontradiksi</li>
    <li>Penulisan bukti dua kolom yang lengkap dan terverifikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal multi-hukum menuntut pembaca merencanakan 1-2 langkah ke depan untuk memprediksi apakah sebuah transformasi akan memperkecil rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sederhanakan dari dalam ke luar untuk ekspresi bersarang atau dorong negasi dari luar ke dalam dengan De Morgan.</li>
    <li>Pantau munculnya pasangan $(x, \neg x)$ atau suku kembar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sederhanakan $(p \to q) \lor (p \to \neg q)$.<br>1. $(\neg p \lor q) \lor (\neg p \lor \neg q)$ (hukum implikasi)<br>2. $(\neg p \lor \neg p) \lor (q \lor \neg q)$ (asosiatif & komutatif)<br>3. $\neg p \lor T$ (idempoten & hukum negasi)<br>4. $T$ (dominasi).</p>
  <ul>
    <li>Sederhanakan: $(p \land (q \lor r)) \lor (p \land \neg q \land \neg r)$! <strong>Kunci:</strong> $p \land [(q \lor r) \lor (\neg q \land \neg r)] \equiv p \land [(q \lor r) \lor \neg(q \lor r)] \equiv p \land T \equiv p$.</li>
    <li>Sederhanakan: $\neg(\neg p \land (p \to q))$! <strong>Kunci:</strong> $p \lor \neg(\neg p \lor q) \equiv p \lor (p \land \neg q) \equiv p$ (absorpsi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci evaluasi dan perbandingan metode ada pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji integrasi seluruh materi Bab 2-13 dalam satu set soal.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Terjebak memanjangkan ekspresi dengan distributif berulang padahal ada jalan pintas De Morgan atau absorpsi.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan dan perbandingan jalur alternatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada telaah dua solusi berbeda untuk soal yang sama guna mengasah kepekaan efisiensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membandingkan jalur solusi aljabar pendek vs panjang dan mengevaluasi validitas tiap langkahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis jalur langsung (memakai absorpsi/De Morgan awal) vs jalur ekspansi distributif</li>
    <li>Identifikasi hukum mana yang paling banyak memangkas langkah</li>
    <li>Audit mandiri terhadap hasil akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua bukti berbeda dikatakan sama sahnya selama setiap langkahnya valid, tetapi bukti dengan langkah lebih sedikit umumnya lebih kecil risikonya terhadap galat hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis dua jalur berbeda untuk soal terpilih.</li>
    <li>Hitung jumlah langkah masing-masing jalur.</li>
    <li>Periksa kesesuaian kedua hasil akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\neg(p \lor (\neg p \land q))$: Jalur A (pakai absorpsi negasi dulu) memberi $p \lor q$ di dalam kurung, lalu De Morgan kedua memberi $\neg p \land \neg q$ (2 langkah!). Jalur B (De Morgan dulu lalu distributif) memerlukan 5 langkah untuk sampai ke hasil identik $\neg p \land \neg q$.</p>
  <ul>
    <li>Tunjukkan jalur terpendek untuk membuktikan $p \land (\neg p \lor q) \equiv p \land q$! <strong>Kunci:</strong> 2 langkah: distributif $(p \land \neg p) \lor (p \land q)$, lalu negasi & identitas $F \lor (p \land q) \equiv p \land q$.</li>
    <li>Jika Jalur A berhenti di $(p \lor q) \land \neg r$ dan Jalur B berhenti di $(p \land \neg r) \lor (q \land \neg r)$, apakah keduanya saling salah? <strong>Kunci:</strong> Tidak; keduanya ekuivalen satu sama lain lewat hukum distributif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan efisiensi bukti aljabar manual.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kematangan strategis pembaca dalam memilih urutan hukum.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalahkan jawaban yang benar hanya karena bentuk akhirnya berbeda urutan komutatif atau bentuk terfaktor.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Latihan mandiri setara ujian beserta pemeriksaan akhir</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada paket soal sintetis yang meniru format evaluasi akademik lengkap dengan uji verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyelesaikan soal penyetaraan dan pembuktian ekuivalensi secara mandiri lalu memeriksa hasilnya dengan uji titik penyangkal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal buktikan ekuivalensi tanpa tabel</li>
    <li>Soal tentukan ekuivalen atau tidak (berikan contoh penyangkal jika tidak)</li>
    <li>Protokol pemeriksaan akhir sebelum menyerahkan jawaban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi penguasaan ekuivalensi menguji dua keterampilan terpisah: kemampuan membuktikan kesetaraan sejati dan kemampuan menolak klaim palsu dengan contoh penyangkal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi jenis soal (buktikan vs bantah vs sederhanakan).</li>
    <li>Eksekusi bukti dua kolom atau contoh penyangkal eksplisit.</li>
    <li>Lakukan uji titik pada $2$ valuasi untuk memastikan konsistensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tentukan apakah $(p \lor q) \to r$ ekuivalen dengan $(p \to r) \lor (q \to r)$. Uji $(p, q, r) = (B, S, S)$: ruas kiri $(B \lor S) \to S = S$; ruas kanan $(B \to S) \lor (S \to S) = S \lor B = B$. Karena berbeda, keduanya <strong>tidak ekuivalen</strong> (yang benar adalah $(p \to r) \land (q \to r)$).</p>
  <ul>
    <li>Tentukan ekuivalen atau tidak: $p \to (q \to r)$ vs $(p \land q) \to r$! <strong>Kunci:</strong> Ekuivalen; $\neg p \lor (\neg q \lor r) \equiv \neg(p \land q) \lor r \equiv (p \land q) \to r$.</li>
    <li>Tentukan ekuivalen atau tidak: $(p \land q) \to r$ vs $(p \to r) \land (q \to r)$! <strong>Kunci:</strong> Tidak ekuivalen; uji $(p, q, r) = (B, S, S)$ memberi kiri $(S \to S) = B$, kanan $(S \land B) = S$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 16. Penerapan ekuivalensi ke soal cerita nyata dimulai pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan terakhir dari latihan simbolik murni menuju pemodelan konteks nyata di Bab 17-18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung memulai bukti aljabar panjang untuk klaim yang sebenarnya salah (sebaiknya uji satu titik cepat dulu jika masih ragu).</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Soal cerita syarat majemuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membaca aturan tertulis dalam bahasa Indonesia, memodelkannya ke rumus proposisional, menyederhanakannya, dan menafsirkan kembali artinya.</p>

  <details>
  <summary><h3>A. Membaca dan memilah aturan kalimat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada identifikasi klausa atomik dan kata hubung logika dalam teks syarat majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memecah paragraf aturan atau syarat pendaftaran menjadi daftar proposisi atomik yang jelas tanpa ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menandai kata hubung logis: 'dan', 'atau', 'kecuali', 'tidak keduanya', 'jika ... maka', 'hanya jika'</li>
    <li>Menentukan batas cakupan kata ingkar 'tidak' dalam kalimat majemuk</li>
    <li>Menetapkan huruf variabel ($p, q, r$) untuk pernyataan positif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proposisi atomik dalam pemodelan teks sebaiknya didefinisikan dalam bentuk kalimat positif (tanpa kata 'tidak') agar negasinya dapat dituliskan dengan tegas sebagai $\neg p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Daftar semua syarat dasar dalam bentuk kalimat afirmatif positif.</li>
    <li>Tandai kata hubung logis beserta tanda kurung yang mengikuti struktur kalimat.</li>
    <li>Periksa apakah kata 'atau' bermakna inklusif (default dalam logika) atau eksklusif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kalimat: 'Pelamar lolos seleksi berkas jika ijazah terverifikasi dan tidak memiliki catatan pelanggaran, atau memiliki surat rekomendasi khusus.' Variabel positif: $p$ = ijazah terverifikasi, $q$ = memiliki catatan pelanggaran, $r$ = memiliki surat rekomendasi khusus.</p>
  <ul>
    <li>Definisikan variabel positif untuk kalimat: 'Akses ditolak jika akun tidak aktif atau kata sandi salah'! <strong>Kunci:</strong> $p$ = akun aktif, $q$ = kata sandi benar, $r$ = akses diberikan.</li>
    <li>Mengapa variabel atomik sebaiknya tidak memuat kata 'tidak'? <strong>Kunci:</strong> Agar saat kalimat aslinya dinegasikan tidak muncul negasi tersembunyi yang menyulitkan penerapan Hukum De Morgan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilahan kalimat proposisional. Analisis teks yang memuat kuantor ('setiap', 'beberapa') dibahas pada Logika Predikat.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 17 dengan disiplin pemodelan sebelum menyusun rumus di subbab B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan dua kejadian berbeda ke dalam satu huruf variabel sehingga hubungan logis di dalamnya tidak bisa disederhanakan.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.); Epp, S. S. (2020). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun rumus proposisional dari aturan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerjemahan akurat struktur syarat menjadi ekspresi logika bertanda kurung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun rumus proposisional dari aturan cerita dengan tanda kurung yang tepat sesuai makna kalimat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan 'kecuali jika $q$' sebagai $\neg q \to p$ atau $p \lor q$</li>
    <li>Penerjemahan '$p$ hanya jika $q$' sebagai $p \to q$ (bukan $q \to p$)</li>
    <li>Penempatan tanda kurung untuk menghilangkan ambiguitas antara $(p \land q) \lor r$ dan $p \land (q \lor r)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan formal, ungkapan '$A$ hanya jika $B$' diterjemahkan sebagai $A \to B$, sedangkan '$A$ asalkan $B$' atau '$A$ jika $B$' diterjemahkan sebagai $B \to A$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah tiap klausa ke bentuk simbolik memakai variabel dari subbab A.</li>
    <li>Bubuhkan tanda kurung di sekitar klausa yang disatukan tanda koma atau struktur anak kalimat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Melanjutkan contoh subbab A: 'akses diberikan ($r$) jika (ijazah terverifikasi ($p$) dan tidak melanggar ($\neg q$)), atau memiliki rekomendasi ($r_s$)' ditulis sebagai $((p \land \neg q) \lor r_s) \to r$.</p>
  <ul>
    <li>Terjemahkan ke simbol: 'Anda tidak boleh mendaftar kecuali berumur minimal 17 tahun ($p$) dan membawa KTP ($q$)'! <strong>Kunci:</strong> $\neg(p \land q) \to \neg d$ (atau $d \to (p \land q)$).</li>
    <li>Mengapa 'Lampu menyala hanya jika sakelar ditekan' ditulis $l \to s$ bukan $s \to l$? <strong>Kunci:</strong> Karena jika lampu menyala, sakelar pasti ditekan; namun menekan sakelar belum tentu menyalakan lampu (misalnya listrik padam).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penekanan penuh tentang nuansa 'hanya jika' dan syarat perlu-cukup dibahas juga di Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan masukan utama bagi penyederhanaan aturan di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerjemahkan '$A$ hanya jika $B$' menjadi $B \to A$.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan rumus syarat majemuk</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerapan De Morgan, implikasi, distributif, dan absorpsi untuk memangkas aturan berbelit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyederhanakan rumus hasil pemodelan aturan menjadi bentuk paling ringkas dan transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan negasi berlapis pada klausul pengecualian ('tidak boleh jika tidak ...')</li>
    <li>Menerapkan hukum absorpsi untuk mendeteksi syarat mubazir</li>
    <li>Mencatat alasan hukum pada tiap penyederhanaan aturan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu aturan baru hasil penyederhanaan dijamin adil dan identik keputusannya dengan aturan lama apabila keduanya terbukti ekuivalen secara logis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Eliminasi panah jika perlu atau dorong negasi menggunakan Hukum De Morgan.</li>
    <li>Sederhanakan dengan distributif, absorpsi, dan idempoten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Aturan: 'Tidak benar bahwa peserta tidak lulus jika tidak hadir atau nilainya kurang.' Jika $h$ = hadir, $n$ = nilai cukup, $L$ = lulus: negasi syarat gagal adalah $\neg(\neg h \lor \neg n) \equiv \neg\neg h \land \neg\neg n \equiv h \land n$ (peserta lulus jika hadir dan nilainya cukup).</p>
  <ul>
    <li>Sederhanakan aturan kelulusan berikut: $(p \land q) \lor (p \land \neg q)$! <strong>Kunci:</strong> $p$ (syarat $q$ ternyata tidak berpengaruh terhadap hasil).</li>
    <li>Sederhanakan negasi dari aturan 'Pelanggan gratis ongkir jika belanja $\ge 100$ ribu ($p$) atau memiliki voucher ($q$)': $\neg(p \lor q)$! <strong>Kunci:</strong> $\neg p \land \neg q$ (dikenai ongkir jika belanja $< 100$ ribu dan tidak punya voucher).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyederhanaan satu paket aturan proposisional. Evaluasi dua aturan yang dibandingkan ada di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh alat Bab 2-13 ke masalah kebijakan nyata.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengubah struktur aturan tanpa membuktikan ekuivalensi sehingga mengubah siapa yang lolos atau ditolak.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan kembali rumus sederhana ke bahasa jelas</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerjemahan balik simbol akhir ke kalimat bahasa Indonesia yang mudah dipahami pembaca awam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan rumus logis akhir menjadi kalimat aturan yang singkat, jelas, dan bebas dari ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah $\neg p \land \neg q$ menjadi kalimat positif-ringkas ('keduanya tidak ...')</li>
    <li>Menguji apakah kalimat terjemahan baru dapat dipahami tanpa pengetahuan simbol logika</li>
    <li>Verifikasi dua arah: terjemahkan balik kalimat akhir ke simbol dan cocokkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tafsiran akhir disebut akurat apabila terjemahan baliknya menghasilkan rumus yang ekuivalen secara logis dengan rumus sederhana hasil perhitungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ganti setiap variabel dengan makna bahasa aslinya.</li>
    <li>Rangkai dengan kata hubung bahasa Indonesia baku yang tepat.</li>
    <li>Uji satu kasus nyata (diterima) dan satu kasus ditolak terhadap aturan asli maupun aturan baru.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika rumus akhir adalah $p \land \neg q$ dengan $p$ = membawa kartu pelajar dan $q$ = terlambat, tafsiran jelas adalah: 'Siswa diperbolehkan masuk jika membawa kartu pelajar dan tidak terlambat.'</p>
  <ul>
    <li>Tafsirkan kembali $\neg(p \land q)$ menjadi kalimat jelas dengan $p$ = suhu tinggi dan $q$ = tekanan tinggi! <strong>Kunci:</strong> 'Suhu tidak tinggi atau tekanan tidak tinggi' (keduanya tidak boleh tinggi bersamaan).</li>
    <li>Uji kasus $(p, q) = (B, S)$ pada kalimat hasil terjemahan Anda! <strong>Kunci:</strong> Suhu tinggi tetapi tekanan tidak tinggi, sehingga syarat tetap terpenuhi ($B$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Gaya penulisan hukum kontrak profesional berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan siklus pemodelan (teks $\to$ simbol $\to$ sederhanakan $\to$ teks).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalin rumus mentah seperti 'bukan $p$ atau bukan $q$' tanpa mengembalikannya ke makna konkret benda/kejadiannya.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.).</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan konsistensi keputusan pada kasus tepi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada uji skenario nyata (edge cases) untuk memastikan aturan sederhana identik dengan aturan awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun kasus tepi nyata untuk mengaudit kesetaraan aturan tertulis sebelum dan sesudah disederhanakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan kasus tepi: hanya syarat A terpenuhi, hanya syarat B terpenuhi, keduanya terpenuhi, tidak satu pun terpenuhi</li>
    <li>Membandingkan keputusan (lolos/ditolak) antara aturan asli dan aturan baru</li>
    <li>Dokumentasi hasil audit kasus dalam tabel ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kasus uji nyata berfungsi sebagai valuasi konkret yang membumikan verifikasi abstrak tabel kebenaran ke keputusan operasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun minimal 4 skenario uji yang mencakup kombinasi berbeda dari variabel utama.</li>
    <li>Evaluasi keputusan pada teks aturan asli dan teks aturan sederhana.</li>
    <li>Pastikan seluruh keputusan cocok.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menguji aturan diskon awal 'diskon jika beli A, atau beli A dan pakai kupon' vs aturan baru 'diskon jika beli A': (1) beli A tanpa kupon $\to$ keduanya Ya; (2) beli A dengan kupon $\to$ keduanya Ya; (3) tidak beli A pakai kupon $\to$ keduanya Tidak; (4) tidak beli A tanpa kupon $\to$ keduanya Tidak.</p>
  <ul>
    <li>Susun satu kasus uji yang membuktikan kesalahan jika aturan 'tidak boleh parkir kecuali pegawai ($p$) dan punya stiker ($q$)' disederhanakan menjadi 'pegawai atau punya stiker'! <strong>Kunci:</strong> Kasus pegawai tanpa stiker ($p = B, q = S$): aturan asli menolak, sedangkan aturan salah mengizinkan.</li>
    <li>Berapa skenario minimum untuk menguji seluruh kombinasi aturan 3 syarat? <strong>Kunci:</strong> $2^3 = 8$ skenario.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 17. Studi kasus perbandingan dua aturan sekaligus dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode audit operasional yang dipakai langsung pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya menguji kasus ideal (semua syarat terpenuhi) dan melewatkan kasus batas.</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penyederhanaan aturan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kajian kasus utuh pembandingan dan penyederhanaan dua kebijakan atau syarat majemuk dari dokumen terpisah hingga keputusan akhir.</p>

  <details>
  <summary><h3>A. Membaca dan membandingkan dua rumusan syarat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada telaah dua versi aturan (misalnya aturan lama vs aturan baru, atau kebijakan dua divisi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengidentifikasi apakah dua rumusan kebijakan yang tampak berbeda sebenarnya ekuivalen atau memiliki celah perbedaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh dua versi aturan administrasi atau izin akses sistem</li>
    <li>Pemetaan variabel bersama yang seragam untuk kedua versi</li>
    <li>Menandai perbedaan kata hubung dan letak negasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua kebijakan $K_1$ dan $K_2$ disebut konsisten/ekuivalen apabila $K_1 \equiv K_2$; apabila $K_1 \not\equiv K_2$, setiap valuasi penyangkalnya merepresentasikan kasus celah kebijakan (<em>policy gap</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan satu daftar variabel atomik yang sama untuk menerjemahkan $K_1$ dan $K_2$.</li>
    <li>Tulis kedua rumus secara berdampingan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Divisi A menulis 'akses diberikan jika staf tetap ($p$) atau (magang ($q$) dan disetujui manajer ($r$))'. Divisi B menulis 'akses diberikan jika (staf tetap atau magang) dan (staf tetap atau disetujui manajer)'. Diperlukan pengujian apakah kedua divisi benar-benar sepakat.</p>
  <ul>
    <li>Sebutkan rumus logis Divisi A dan Divisi B pada contoh di atas! <strong>Kunci:</strong> $K_A = p \lor (q \land r)$ dan $K_B = (p \lor q) \land (p \lor r)$.</li>
    <li>Mengapa penting memakai kamus variabel yang sama saat membandingkan dua dokumen kebijakan? <strong>Kunci:</strong> Agar perbedaan redaksi kata tidak disalahartikan sebagai perbedaan logika.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kajian kasus ini berfokus pada analisis logika proposisional, bukan penafsiran hukum perdata atau regulasi tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 18 dengan kasus pembandingan dua aturan nyata.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerjemahkan kata kunci yang sama dengan dua huruf variabel berbeda di kedua dokumen.</li>
  </ul>

  <p><strong>Sumber:</strong> Copi, I. M., Cohen, C., & Rodych, V. (2019). Introduction to Logic (15th ed.).</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model aljabar lengkap dari kasus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penerjemahan aturan berlapis tiga variabel ke dalam rumus proposisional lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun model simbolik yang bersih untuk aturan syarat ganda dengan pengecualian dan kondisi penolakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan syarat penerimaan dan syarat penolakan dalam satu ekspresi</li>
    <li>Penerjemahan aturan penolakan sebagai negasi dari syarat penerimaan</li>
    <li>Pemeriksaan kelengkapan seluruh kondisi pada kasus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika aturan terdiri atas syarat penerimaan $S$ dan syarat diskualifikasi $D$, maka aturan keputusan akhir secara logis adalah $S \land \neg D$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kelompokkan semua kondisi positif dalam blok $S$.</li>
    <li>Kelompokkan semua kondisi penghalang/diskualifikasi dalam blok $D$.</li>
    <li>Gabungkan menjadi $S \land \neg D$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Syarat beasiswa: $(p$: nilai tinggi, $q$: aktif organisasi, $r$: sudah menerima beasiswa lain). Aturan berbunyi 'lolos jika nilai tinggi atau aktif organisasi, dan tidak sedang menerima beasiswa lain'. Modelnya adalah $(p \lor q) \land \neg r$. Versi penolakan (tidak lolos) adalah $\neg((p \lor q) \land \neg r) \equiv (\neg p \land \neg q) \lor r$.</p>
  <ul>
    <li>Susun rumus kondisi 'tidak lolos' dari syarat penerimaan $p \land (q \lor r)$ dengan diskualifikasi $d$! <strong>Kunci:</strong> $\neg(p \land (q \lor r) \land \neg d) \equiv \neg p \lor (\neg q \land \neg r) \lor d$.</li>
    <li>Jika $r$ = sudah menerima beasiswa lain bernilai $B$, apa hasil aturan $(p \lor q) \land \neg r$? <strong>Kunci:</strong> $S$ (ditolak) berapa pun nilai $p$ dan $q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan di sini berfokus pada logika biner lolos/tidak lolos; sistem skor berbobot berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan rumus lengkap yang akan disederhanakan pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyatukan syarat penerimaan dan penolakan dengan $\lor$ alih-alih $\land \neg$.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan dan menguji ekuivalensi dua aturan</h3></summary>

  <p><strong>Catatan:</strong> Fokus membuktikan apakah $K_1 \equiv K_2$ atau menemukan kasus celah kebijakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menggunakan deret penyetaraan aljabar untuk membandingkan dua rumusan kebijakan serta menemukan apakah keduanya ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian kesetaraan dua kebijakan memakai hukum distributif dan De Morgan</li>
    <li>Pencarian celah kebijakan jika kedua rumus tidak ekuivalen</li>
    <li>Menghasilkan satu rumusan baku yang paling ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh Divisi A dan Divisi B di subbab A, hukum distributif kedua langsung membuktikan $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$, sehingga kedua kebijakan identik seratus persen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sederhanakan $K_1$ dan $K_2$ secara terpisah (strategi bertemu di tengah, Bab 13).</li>
    <li>Jika hasilnya sama, kedua kebijakan konsisten; jika berbeda, cari valuasi penyangkalnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Divisi A: $p \lor (q \land r)$. Divisi B: $(p \lor q) \land (p \lor r)$. Berdasarkan hukum distributif kedua, $K_A \equiv K_B$. Maka cukup gunakan rumusan Divisi A karena hanya memerlukan 3 penyebutan syarat dibanding 4 pada Divisi B.</p>
  <ul>
    <li>Bandingkan $K_1 = \neg(p \land q)$ dan $K_2 = \neg p \lor \neg q$: konsisten atau berbeda? <strong>Kunci:</strong> Konsisten (ekuivalen berdasarkan Hukum De Morgan pertama).</li>
    <li>Bandingkan $K_1 = p \to (q \land r)$ dan $K_2 = (p \to q) \land (p \to r)$! <strong>Kunci:</strong> Konsisten (ekuivalen lewat hukum implikasi dan distributif).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menguji konsistensi logis; penilaian keadilan substantif kebijakan berada di luar cakupan matematika.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh keterampilan pembuktian Bab 13 pada kasus praktis.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira dua kebijakan berbeda hanya karena panjang kalimatnya berbeda.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

  <details>
  <summary><h3>D. Menilai efisiensi dan kejelasan rumusan akhir</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada evaluasi pilihan rumusan berdasarkan jumlah syarat, kemudahan baca, dan minimnya negasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu merekomendasikan rumusan kebijakan terbaik di antara beberapa bentuk yang ekuivalen secara logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik evaluasi: jumlah klausa, jumlah negasi berlapis, kemudahan verifikasi oleh petugas lapangan</li>
    <li>Mengapa menghindari negasi bersarang memperkecil salah baca operasional</li>
    <li>Menyajikan perbandingan sebelum vs sesudah dalam tabel ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di antara beberapa rumusan ekuivalen, rumusan optimal adalah rumusan dengan biaya literal rendah, bebas negasi di depan kurung, dan selaras dengan alur kerja pembaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan jumlah klausa dan jumlah negasi setiap versi.</li>
    <li>Pilih versi yang paling singkat dan paling minim potensi salah tafsir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Versi awal 'bukan tidak hadir dan bukan tidak bayar' ($\neg\neg h \land \neg\neg b$) memiliki 4 kata negasi dan rawan membingungkan. Versi akhir 'hadir dan membayar' ($h \land b$) memiliki 0 kata negasi, ekuivalen seratus persen, dan jauh lebih mudah diverifikasi petugas.</p>
  <ul>
    <li>Antara $\neg(p \lor q)$ ('tidak benar bahwa A atau B') dan $\neg p \land \neg q$ ('tidak A dan tidak B'), manakah yang lebih jelas bagi petugas pemeriksa lapangan? <strong>Kunci:</strong> $\neg p \land \neg q$, karena langsung menyatakan dua hal yang harus diperiksa satu per satu tanpa negasi di luar kurung.</li>
    <li>Sebutkan dua keuntungan menyederhanakan aturan sebelum diterapkan dalam kode perangkat lunak! <strong>Kunci:</strong> Memperkecil risiko bug kondisi dan mempermudah pembacaan/pemeliharaan kode.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi kejelasan logika, bukan uji keterbacaan psikolinguistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus dengan rekomendasi praktis yang terukur.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih bentuk aljabar yang pendek tetapi penuh tanda negasi tersembunyi sehingga menyulitkan petugas manusia.</li>
  </ul>

  <p><strong>Sumber:</strong> Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi bukti penyetaraan aturan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pencatatan transparan setiap langkah perubahan kebijakan untuk keperluan audit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun ringkasan dokumentasi audit yang memuat rumusan awal, rantai bukti ekuivalensi, kasus uji, dan rumusan final.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan audit aturan: kamus variabel, rumus awal, rantai hukum, kasus uji, rumus akhir</li>
    <li>Pentingnya keterlacakan agar revisi kebijakan dapat dipertanggungjawabkan</li>
    <li>Penandaan asumsi cakupan aturan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi audit ekuivalensi merupakan rekaman tertulis yang menjamin bahwa penyederhanaan aturan tidak mengubah hak atau kewajiban siapa pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat versi asli dan definisi variabel.</li>
    <li>Tulis rantai penyetaraan lengkap dengan nama hukum tiap baris.</li>
    <li>Sertakan minimal 2 kasus uji diterima dan 2 kasus uji ditolak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Catatan audit ringkas mencantumkan: (1) Variabel $p, q, r$; (2) Aturan lama $K_1 = (p \lor q) \land (p \lor r)$; (3) Bukti: $K_1 \equiv p \lor (q \land r)$ (Hukum Distributif Kedua); (4) Uji: $(S, B, B) \to B$, $(S, B, S) \to S$; (5) Aturan baru disetujui.</p>
  <ul>
    <li>Komponen apa saja yang wajib ada agar revisi aturan dapat diaudit pihak ketiga? <strong>Kunci:</strong> Kamus variabel, rumusan asli, bukti penyetaraan beranotasi hukum, kasus uji, dan rumusan akhir.</li>
    <li>Mengapa kasus uji tetap perlu dicantumkan walaupun bukti aljabar sudah lengkap? <strong>Kunci:</strong> Untuk memverifikasi bahwa penerjemahan dari teks ke simbol di langkah awal tidak keliru.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup Bab 18. Bab penutup (Bab 19) memperkenalkan prinsip dualitas dan reduksi himpunan perangkai.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh aplikasi terapan Buku 06 sebelum penguatan struktural akhir di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghapus rumusan asli setelah penyederhanaan sehingga tidak ada jejak audit untuk pemeriksaan ulang.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.).</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Prinsip dualitas dan reduksi perangkai</h2></summary>

<p><strong>Catatan:</strong> Bab tambahan ini merangkum pola simetri seluruh hukum Buku 06 melalui prinsip dualitas serta menunjukkan bagaimana seluruh perangkai dapat direduksi ke himpunan lengkap minimal.</p>

  <details>
  <summary><h3>A. Pengertian dualitas dalam logika proposisional</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada aturan menukar $\land \leftrightarrow \lor$ dan $T \leftrightarrow F$ untuk membentuk dual suatu rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membentuk dual $A^d$ dari sembarang rumus $A$ yang hanya memuat $\neg, \land, \lor, T, F$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dual $A^d$: tukar semua $\land$ menjadi $\lor$, $\lor$ menjadi $\land$, $T$ menjadi $F$, dan $F$ menjadi $T$ (tanda $\neg$ dan variabel tetap)</li>
    <li>Mengapa dualitas membuat setiap hukum pada Bab 2-10 selalu muncul berpasangan</li>
    <li>Contoh pasangan dual: identitas, dominasi, idempoten, komutatif, asosiatif, distributif, De Morgan, absorpsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rumus $A$ yang hanya menggunakan $\neg, \land, \lor, T, F$, dual $A^d$ diperoleh dengan melakukan substitusi serentak $\land \leftrightarrow \lor$ dan $T \leftrightarrow F$ sambil membiarkan variabel serta $\neg$ tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah setiap $\land$ menjadi $\lor$ dan sebaliknya.</li>
    <li>Ubah setiap $T$ menjadi $F$ dan sebaliknya.</li>
    <li>Biarkan tanda $\neg$, variabel, dan tanda kurung tetap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dual dari hukum identitas disjungsi $p \lor F \equiv p$ adalah hukum identitas konjungsi $p \land T \equiv p$. Dual dari Hukum De Morgan pertama $\neg(p \land q) \equiv \neg p \lor \neg q$ adalah Hukum De Morgan kedua $\neg(p \lor q) \equiv \neg p \land \neg q$.</p>
  <ul>
    <li>Tuliskan dual dari hukum absorpsi $p \lor (p \land q) \equiv p$! <strong>Kunci:</strong> $p \land (p \lor q) \equiv p$.</li>
    <li>Tuliskan dual dari hukum distributif $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$! <strong>Kunci:</strong> $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prinsip dualitas dasar ini hanya berlaku langsung untuk rumus yang hanya memuat $\neg, \land, \lor, T, F$ (hilangkan $\to$ dan $\leftrightarrow$ terlebih dahulu).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh pasangan hukum yang dipelajari pada Bab 2-10 dalam satu prinsip simetri tunggal.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Ikut menukar tanda negasi atau variabel menjadi negasinya saat membentuk dual.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Boole, G. (1854). An Investigation of the Laws of Thought.</p>

  </details>

  <details>
  <summary><h3>B. Teorema dualitas untuk ekuivalensi logis</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada bukti mengapa jika $A \equiv B$ maka $A^d \equiv B^d$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membuktikan dan memanfaatkan teorema dualitas bahwa setiap ekuivalensi valid otomatis melahirkan ekuivalensi dual yang juga valid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi teorema dualitas: $A \equiv B \iff A^d \equiv B^d$</li>
    <li>Hubungan $A^d$ dengan negasi dari $A$ saat seluruh variabel diganti negasinya</li>
    <li>Menghemat separuh beban pembuktian hukum aljabar logika</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema dualitas menyatakan bahwa apabila dua rumus $A$ dan $B$ (hanya memuat $\neg, \land, \lor, T, F$) memenuhi $A \equiv B$, maka dualnya juga memenuhi $A^d \equiv B^d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Buktikan satu sisi pasangan hukum secara lengkap.</li>
    <li>Ambil dual kedua sisi untuk memperoleh pembuktian sisi pasangannya secara gratis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Setelah membuktikan bahwa $p \lor (\neg p \land q) \equiv p \lor q$, dengan prinsip dualitas kita langsung memperoleh identitas dualnya tanpa pembuktian ulang: $p \land (\neg p \lor q) \equiv p \land q$.</p>
  <ul>
    <li>Tentukan identitas dual yang langsung terbukti dari hukum dominasi $p \lor T \equiv T$! <strong>Kunci:</strong> $p \land F \equiv F$.</li>
    <li>Mengapa $p \lor \neg p \equiv T$ memiliki dual $p \land \neg p \equiv F$? <strong>Kunci:</strong> Menukar $\lor \to \land$ dan $T \to F$ sambil membiarkan $p$ dan $\neg p$ tetap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal induksi struktural untuk teorema dualitas berada pada level logika lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman konseptual yang memperlihatkan keindahan struktur aljabar Boolean.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan teorema dualitas pada rumus yang masih memuat implikasi $\to$ tanpa mengonversinya ke $\neg p \lor q$ terlebih dahulu.</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Brown, F. M. (2003). Boolean Reasoning.</p>

  </details>

  <details>
  <summary><h3>C. Reduksi ke pasangan perangkai lengkap minimal</h3></summary>

  <p><strong>Catatan:</strong> Fokus menunjukkan bahwa himpunan $\{\neg, \land\}$ dan $\{\neg, \lor\}$ sudah cukup menyatakan seluruh rumus proposisional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mereduksi sembarang rumus proposisional sehingga hanya memakai pasangan perangkai $\{\neg, \land\}$ atau hanya $\{\neg, \lor\}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan $\lor$ memakai $\{\neg, \land\}$ melalui De Morgan: $p \lor q \equiv \neg(\neg p \land \neg q)$</li>
    <li>Menyatakan $\land$ memakai $\{\neg, \lor\}$ melalui De Morgan: $p \land q \equiv \neg(\neg p \lor \neg q)$</li>
    <li>Menyatakan $\to$ memakai $\{\neg, \lor\}$ ($\neg p \lor q$) atau $\{\neg, \land\}$ ($\neg(p \land \neg q)$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu himpunan perangkai disebut lengkap secara fungsional apabila setiap fungsi kebenaran dapat dinyatakan menggunakan perangkai di dalam himpunan tersebut saja. Dua contoh minimal standar adalah $\{\neg, \land\}$ dan $\{\neg, \lor\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: Hilangkan seluruh $\leftrightarrow$ dan $\to$ (Bab 11).</li>
    <li>Langkah 2: Jika target $\{\neg, \land\}$, ubah setiap $A \lor B$ menjadi $\neg(\neg A \land \neg B)$.</li>
    <li>Jika target $\{\neg, \lor\}$, ubah setiap $A \land B$ menjadi $\neg(\neg A \lor \neg B)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Nyatakan $p \to q$ hanya dengan $\{\neg, \land\}$: mulai dari $p \to q \equiv \neg p \lor q$, lalu terapkan negasi ganda dan De Morgan kedua menjadi $\neg(p \land \neg q)$.</p>
  <ul>
    <li>Ubah $p \lor q$ menjadi bentuk yang hanya memakai $\neg$ dan $\land$! <strong>Kunci:</strong> $\neg(\neg p \land \neg q)$.</li>
    <li>Ubah $p \land q$ menjadi bentuk yang hanya memakai $\neg$ dan $\lor$! <strong>Kunci:</strong> $\neg(\neg p \lor \neg q)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti formal kelengkapan fungsional umum menggunakan Bentuk Normal Disjungtif (DNF) menjadi topik Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Hukum De Morgan dengan fondasi teori komputasi dan Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira himpunan $\{\land, \lor\}$ tanpa $\neg$ sudah lengkap (padahal tidak dapat menyatakan negasi atau fungsi tidak monoton).</li>
  </ul>

  <p><strong>Sumber:</strong> Enderton, H. B. (2001). A Mathematical Introduction to Logic (2nd ed.); Rosen, K. H. (2019). Discrete Mathematics.</p>

  </details>

  <details>
  <summary><h3>D. Pengantar gerbang universal NAND dan NOR</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada reduksi ekstrem ke satu perangkai tunggal: NAND ($\uparrow$) atau NOR ($\downarrow$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengekspresikan $\neg, \land, \lor$ hanya menggunakan operator tunggal NAND atau NOR berdasarkan Hukum De Morgan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi NAND ($p \mid q \equiv \neg(p \land q)$) dan NOR ($p \downarrow q \equiv \neg(p \lor q)$)</li>
    <li>Menyatakan negasi: $\neg p \equiv p \mid p$ dan $\neg p \equiv p \downarrow p$</li>
    <li>Menyatakan konjungsi dan disjungsi memakai NAND saja atau NOR saja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Sheffer stroke (NAND, $p \mid q \equiv \neg(p \land q)$) dan Peirce arrow (NOR, $p \downarrow q \equiv \neg(p \lor q)$) masing-masing membentuk himpunan lengkap fungsional berukuran satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk NAND: $\neg p \equiv p \mid p$; $p \land q \equiv (p \mid q) \mid (p \mid q)$; $p \lor q \equiv (p \mid p) \mid (q \mid q)$.</li>
    <li>Untuk NOR: $\neg p \equiv p \downarrow p$; $p \lor q \equiv (p \downarrow q) \downarrow (p \downarrow q)$; $p \land q \equiv (p \downarrow p) \downarrow (q \downarrow q)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pembuktian $(p \mid p) \mid (q \mid q) \equiv \neg(\neg p \land \neg q) \equiv p \lor q$ menggunakan definisi NAND, negasi ganda, dan Hukum De Morgan pertama.</p>
  <ul>
    <li>Buktikan bahwa $(p \downarrow p) \downarrow (q \downarrow q) \equiv p \land q$! <strong>Kunci:</strong> $\neg(\neg p \lor \neg q) \equiv \neg\neg p \land \neg\neg q \equiv p \land q$ (De Morgan kedua & negasi ganda).</li>
    <li>Mengapa sebuah chip komputer secara prinsip dapat dibangun hanya dari satu jenis gerbang NAND? <strong>Kunci:</strong> Karena $\neg, \land, \lor$ (dan karenanya seluruh fungsi logika) dapat dirakit dari kombinasi gerbang NAND.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Implementasi fisik transistor CMOS gerbang NAND/NOR berada pada Bidang 04 Kelistrikan dan Bidang 08 Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 14 subbab E ke puncak teori reduksi operator Buku 06.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap operator NAND bersifat asosiatif ($(p \mid q) \mid r$ tidak ekuivalen dengan $p \mid (q \mid r)$).</li>
  </ul>

  <p><strong>Sumber:</strong> Brown, F. M. (2003). Boolean Reasoning (2nd ed.); Huth, M., & Ryan, M. (2004). Logic in Computer Science.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan ke bentuk normal dan fungsi Boolean (Buku 07)</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penutupan Buku 06 yang menyiapkan transisi langsung ke DNF, CNF, dan fungsi Boolean.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu merangkum bagaimana seluruh alat Buku 06 dipakai untuk mengubah rumus sembarang menjadi bentuk normal pada Buku 07.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai konversi: eliminasi $\leftrightarrow/\to$ (Bab 11) $\to$ dorong $\neg$ dengan De Morgan (Bab 8-9) $\to$ distribusi (Bab 7) $\to$ bentuk normal</li>
    <li>Peran hukum identitas, idempoten, dominasi, dan absorpsi dalam merapikan klausa</li>
    <li>Peta batas akhir Buku 06 terhadap Buku 07</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rumus proposisional dapat diubah melalui ekuivalensi Buku 06 menjadi disjungsi dari konjungsi literal (DNF) maupun konjungsi dari disjungsi literal (CNF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Eliminasi $\leftrightarrow$ dan $\to$ menjadi $\neg, \land, \lor$.</li>
    <li>Dorong semua negasi ke dalam atom memakai De Morgan dan negasi ganda (menghasilkan NNF).</li>
    <li>Terapkan distributif sesuai bentuk target (DNF atau CNF) lalu rapikan dengan idempoten, negasi, dan absorpsi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk menyiapkan $p \to (q \land r)$ ke bentuk normal: ubah menjadi $\neg p \lor (q \land r)$ (sudah berbentuk DNF), atau distribusikan menjadi $(\neg p \lor q) \land (\neg p \lor r)$ (sudah berbentuk CNF).</p>
  <ul>
    <li>Ubah $\neg(p \to q) \lor r$ menjadi bentuk bebas tanda panah dan bebas negasi di depan kurung! <strong>Kunci:</strong> $(p \land \neg q) \lor r$.</li>
    <li>Ubah $(p \land \neg q) \lor r$ ke bentuk konjungsi dari disjungsi dengan hukum distributif kedua! <strong>Kunci:</strong> $(p \lor r) \land (\neg q \lor r)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyiapkan transisi konseptual ke Buku 07 sebelum sintesis daftar periksa akhir pada Subbab F. Pembahasan penuh DNF/CNF kanonik (minterm, maxterm), tabel fungsi Boolean, dan minimisasi peta Karnaugh dilanjutkan di Buku 07 ("Bentuk Normal dan Fungsi Boolean").</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 19 bab Buku 06 dengan jembatan yang tegas dan bebas tumpang tindih ke Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira semua rumus hasil dorongan De Morgan otomatis sudah berbentuk DNF atau CNF tanpa langkah distributif.</li>
  </ul>

  <p><strong>Sumber:</strong> Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.); Munir, R. (2016). Matematika Diskrit.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis peta hukum dan daftar periksa audit ekuivalensi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyusunan peta cepat seluruh hukum ekuivalensi Buku 06 beserta daftar periksa verifikasi bukti aljabar agar pembaca dapat mengaudit transformasi panjang secara mandiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memilih urutan hukum ekuivalensi yang tepat untuk suatu rumus kompleks dan memverifikasi setiap langkah penyederhanaan dengan daftar periksa bebas loncatan logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan 11 keluarga hukum Buku 06: identitas/dominasi, idempoten/negasi, komutatif/asosiatif, distributif/absorpsi, negasi ganda, De Morgan, serta eliminasi implikasi dan biimplikasi</li>
    <li>Peta strategi standar: hilangkan $\leftrightarrow$ dan $\to$ lebih dulu, dorong $\neg$ dengan De Morgan, lalu terapkan distributif, absorpsi, dan perapian konstanta</li>
    <li>Daftar periksa audit empat langkah: setiap baris menyebut satu hukum sah, kurung seimbang, tanda perangkai berubah benar saat dualitas/De Morgan, dan hasil akhir bebas langkah melompat</li>
    <li>Evaluasi mandiri dengan substitusi nilai kebenaran batas (semua $T$ dan semua $F$) sebelum menyatakan dua rumus ekuivalen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit ekuivalensi adalah pemeriksaan sistematis atas rantai transformasi $A_0 \equiv A_1 \equiv \dots \equiv A_k$ untuk memastikan setiap transisi $A_i \equiv A_{i+1}$ merupakan penerapan satu hukum ekuivalensi yang valid (atau komposisi substitusi ekuivalen yang dinyatakan jelas) dengan ruang lingkup tanda kurung yang konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1 (Eliminasi): ganti $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$ dan $p \to q \equiv \neg p \lor q$.</li>
    <li>Langkah 2 (Negasi dalam): terapkan $\neg(\neg p) \equiv p$, $\neg(p \land q) \equiv \neg p \lor \neg q$, dan $\neg(p \lor q) \equiv \neg p \land \neg q$ hingga negasi hanya menempel pada variabel atom.</li>
    <li>Langkah 3 (Reduksi struktur): gunakan distributif, absorpsi $p \lor (p \land q) \equiv p$ dan $p \land (p \lor q) \equiv p$, idempoten, negasi, identitas, serta dominasi untuk memangkas suku berlebih.</li>
    <li>Langkah 4 (Uji silang): cek hasil akhir pada kombinasi nilai kritis (misalnya $p=T, q=F$ dan sebaliknya) serta pastikan prinsip dualitas terpenuhi bila rumus diuji terhadap bentuk dualnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Audit klaim penyederhanaan $\neg(p \to (q \land \neg p)) \equiv p$: langkah pertama mengubah implikasi menjadi $\neg(\neg p \lor (q \land \neg p))$; hukum absorpsi menyederhanakan bagian dalam kurung menjadi $\neg(\neg p)$; negasi ganda menghasilkan $p$. Uji silang saat $p=F, q=T$ memberi ruas kiri $\neg(F \to T) = \neg T = F$ dan ruas kanan $F$ (cocok).</p>
  <ul>
    <li>Sederhanakan dan audit setiap langkah dari $\neg((p \land q) \to p)$ lalu tuliskan hukum yang dipakai pada tiap baris! <strong>Kunci:</strong> $\neg(\neg(p \land q) \lor p) \equiv (p \land q) \land \neg p \equiv (p \land \neg p) \land q \equiv F \land q \equiv F$ (eliminasi implikasi, De Morgan + negasi ganda, asosiatif + komutatif, hukum negasi, hukum dominasi).</li>
    <li>Temukan letak kesalahan pada rantai klaim $\neg(p \lor (q \land r)) \equiv \neg p \land \neg q \land \neg r$ dan perbaiki hasil akhirnya! <strong>Kunci:</strong> Saat mendorong negasi ke dalam $(q \land r)$, perangkai $\land$ lupa ditukar menjadi $\lor$; perbaikan yang benar adalah $\neg p \land (\neg q \lor \neg r)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merupakan penutup resmi Buku 06. Pembahasan algoritma minimisasi tabel/peta Karnaugh, bentuk kanonik penuh (minterm/maxterm), dan perancangan rangkaian logika kombinasional berlanjut ke Buku 07 ("Bentuk Normal dan Fungsi Boolean").</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1 sampai Bab 19 menjadi satu kerangka audit praktis yang siap digunakan pembaca sebagai bekal langsung memasuki Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis dua perubahan hukum besar sekaligus dalam satu baris tanpa label sehingga kesalahan tanda negasi atau kurung tersembunyi.</li>
    <li>Langsung mempercayai hasil penyederhanaan aljabar tanpa uji silang satu atau dua baris nilai kebenaran kritis.</li>
  </ul>

  <p><strong>Sumber:</strong> Epp, S. S. (2020). Discrete Mathematics with Applications (5th ed.); Huth, M., &amp; Ryan, M. (2004). Logic in Computer Science (2nd ed.); Munir, R. (2016). Matematika Diskrit; Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed.).</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Boole, G. (1854). <em>An Investigation of the Laws of Thought</em>. London: Walton and Maberly.</li>
  <li>Brown, F. M. (2003). <em>Boolean Reasoning: The Logic of Boolean Equations</em> (2nd ed.). Mineola, NY: Dover Publications.</li>
  <li>Copi, I. M., Cohen, C., &amp; Rodych, V. (2019). <em>Introduction to Logic</em> (15th ed.). New York: Routledge.</li>
  <li>De Morgan, A. (1847). <em>Formal Logic: Or, The Calculus of Inference, Necessary and Probable</em>. London: Taylor and Walton.</li>
  <li>Enderton, H. B. (2001). <em>A Mathematical Introduction to Logic</em> (2nd ed.). San Diego, CA: Academic Press.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed.). Boston, MA: Cengage Learning.</li>
  <li>Huth, M., &amp; Ryan, M. (2004). <em>Logic in Computer Science: Modelling and Reasoning about Systems</em> (2nd ed.). Cambridge: Cambridge University Press.</li>
  <li>Munir, R. (2016). <em>Matematika Diskrit</em> (Revisi Keenam). Bandung: Informatika.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). New York: McGraw-Hill.</li>
</ul>
