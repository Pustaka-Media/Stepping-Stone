# Bekal riset Buku 18 — Ideal, Kernel, dan Gelanggang Hasil Bagi: Teorema Isomorfisme

**Batas asli:** Batas: ideal, kernel homomorfisme, dan gelanggang hasil bagi sampai teorema isomorfisme. Dekomposisi primer serta teori ideal lanjut di Buku 24; lokalisasi dan spektrum di Buku 25.

**Status:** riset selektif, bukan Blueprint/Brief final; pembuktian tidak otomatis terverifikasi oleh contoh.

## R04-B18-T01 — Ideal memastikan perkalian bebas wakil
- **Layak:** Alasan quotient ring berbeda dari quotient grup aditif.
- **Inti:** Untuk ideal dua sisi I, (r+I)(s+I)=rs+I karena perubahan wakil menambah as+rb+ab∈I.
- **Batas:** Pada ring nonkomutatif perlu ideal dua sisi; subring saja tidak cukup.
- **Ide lokal:** Ide lokal subring Z⊂Q bukan ideal: coset 0+Z=1+Z tetapi dikali 1/2 memberi coset 0 dan 1/2 berbeda.
- **Miskonsepsi:** Setiap quotient grup aditif sudah merupakan quotient ring.
- **Pemilik/rujukan:** Buku 17 pemilik subring; teori grup hasil bagi hanya prasyarat Buku 14.
- **Sumber:** R04-S01; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B18-T02 — Evaluasi dan isomorfisme pertama ke image
- **Layak:** Memberi makna konstruktif pada kernel.
- **Inti:** ev_a:F[x]→F berkernel (x−a), sehingga F[x]/(x−a)≅F; pada map umum R/kerφ≅imφ, bukan otomatis seluruh kodomain.
- **Batas:** F field untuk contoh; nyatakan homomorfisme melestarikan 1 bila itu konvensi dipilih.
- **Ide lokal:** Ide lokal F5, a=2: x²+1 dievaluasi menjadi 0; cek faktor x−2 dan reduksi semua kelas ke konstanta.
- **Miskonsepsi:** Kernel adalah himpunan elemen yang dipetakan ke 1; image selalu seluruh kodomain.
- **Pemilik/rujukan:** Konstruksi ekstensi lewat irreducible milik Buku 20, bukan mengulang evaluasi di sana.
- **Sumber:** R04-S01, R04-S03; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B18-T03 — Maximal/prime terlihat dari quotient; CRT sebagai isomorfisme
- **Layak:** Memisahkan dua level syarat serta aplikasi struktural yang ringkas.
- **Inti:** Untuk ring komutatif ber-1, ideal proper M maksimal iff R/M field; P prima iff R/P domain. CRT Z15≅Z3×Z5 melalui reduksi dua komponen.
- **Batas:** Proper dan 1≠0 wajib; CRT contoh memerlukan 3 dan 5 koprima. Bukti CRT umum belum dibaca.
- **Ide lokal:** Ide lokal Z/(6) punya nol-pembagi; Z/(5) field; enumerasi 15 pasangan CRT untuk melihat bijeksi dan operasi.
- **Miskonsepsi:** Maksimal dan prima selalu sinonim; produk dua field selalu field.
- **Pemilik/rujukan:** Kongruensi elementer milik Teori Bilangan; di sini fokus homomorfisme/quotient. Ideal lanjut Buku 24, lokalisasi/spektrum Buku 25.
- **Sumber:** R04-S01; bagian terbaca pada `sumber_riset_r04.json`.
