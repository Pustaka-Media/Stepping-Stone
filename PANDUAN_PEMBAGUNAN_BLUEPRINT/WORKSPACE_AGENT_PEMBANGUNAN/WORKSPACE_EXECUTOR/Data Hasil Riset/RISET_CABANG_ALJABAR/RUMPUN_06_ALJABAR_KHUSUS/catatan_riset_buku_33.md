# Bekal riset Buku 33 — Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean

**Batas asli:** Batas: teori kisi dan kisi terurut — distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika sederhana di Buku 32; ordinal serta kardinal milik Logika Matematika; kisi untuk kripto di Buku 37.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Derivasi lokal dibedakan dari bukti sumber.

## R06-B33-T01 — Meet/join ditentukan order, bukan aritmetika biasa
- **Layak:** Contoh kisi finite yang tidak bergantung logika proposisi.
- **Inti:** Pada divisors 12 dengan divisibility order, meet=gcd, join=lcm; bottom1 dan top12. Least upper bound berbeda dari maximal element.
- **Batas:** Poset harus punya meet/join untuk setiap pasangan agar lattice. Contoh finite tidak membuktikan semua poset lattice.
- **Ide lokal:** 2∨3=6, 4∧6=2, 4∨6=12. Dua incomparable upper bounds tanpa least menghalangi lattice.
- **Miskonsepsi:** Join selalu penjumlahan dan meet perkalian; setiap poset finite lattice.
- **Pemilik/rujukan:** Gcd/lcm dari aritmatika prasyarat; crypto lattice Buku 37 tidak dibuka.
- **Sumber:** R06-S08, R06-S09; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B33-T02 — M3 complemented tetapi tidak distributive
- **Layak:** Witness kecil memisahkan dua sifat yang sering dianggap ekuivalen.
- **Inti:** Diamond M3 memiliki bottom0, top1, atom a,b,c. Setiap atom punya dua complements; a∧(b∨c)=a tetapi (a∧b)∨(a∧c)=0.
- **Batas:** Nama M3 berarti lattice lima elemen; bukan chain3. Cek all-pairs meet/join lalu witness, bukan bentuk gambar semata.
- **Ide lokal:** Pakai (a,b,c) sebagai certificate nondistributivity; hitung dua complement a.
- **Miskonsepsi:** Complemented otomatis Boolean/distributive; setiap complement tunggal.
- **Pemilik/rujukan:** Equivalence Boolean dengan aljabar milik Buku 32 cukup dirujuk; di Buku 33 fokus sifat umum.
- **Sumber:** R06-S09, R06-S08; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B33-T03 — Distributive tidak otomatis complemented
- **Layak:** Tandingan kebalikan menutup peta sifat.
- **Inti:** Chain 0<a<1 memakai min/max sehingga distributive, tetapi a tidak memiliki complement: a∧x=0 memaksa x=0, lalu a∨x=a≠1.
- **Batas:** Kisi bounded finite; tidak memakai ordinal/kardinal atau teorema representasi infinite.
- **Ide lokal:** Enumerasi tiga kandidat complement a; bandingkan powerset dua atom sebagai kasus Boolean yang sudah dimiliki Buku 32.
- **Miskonsepsi:** Setiap distributive lattice bounded Boolean; complete berarti sekadar punya top/bottom.
- **Pemilik/rujukan:** Hindari pengajaran ulang operasi logika Buku 32 dan Logika Matematika.
- **Sumber:** R06-S09, R06-S08; lihat lingkup pada `sumber_riset_r06.json`.
