# Metode pengukuran Executor R07

Input: `parse_r07.json` dari parser Auditor asli pada commit target,registry/graf saat ini,dan `git show 98916e3:.../spec_buku_N.json`. Baseline metrik Auditor disimpan lengkap dalam `metrik_perbaikan_r07.json`,bukan ditimpa.

- Scope prosedur/notasi/bounds/relasi/contoh/koma/entities:505Brief29–33. Scope tujuan duplikat/sama-Poin/Catatan default:600Brief termasuk28tetap.
- Template:fungsi `rumus_template()` script `cek_struktur_r06.py` asli,membandingkan normalized string Rumus berawalan Rangka argumen dengan gabungan Poin.
- Definisi/Batas identik:jumlah Bab29–33 dengan cardinality set field sama dengan1.
- Goal=first Poin:string equality `Pembaca mampu ` + butir pertama tanpa bullet/titik + titik. Duplikat:jumlah unordered pairs tujuan identik. Frasa merujuk/meet criterion pada tujuan dihitung literal case-insensitive.
- Gap verba/matematika:regex `\b(?:menghitung|memakai|menulis|memperoleh|menyimpulkan|memberi|mendefinisikan)(?=[A-Z0-9(\[∣ΦΨμνρφ])`;counter lexical bukan pemeriksa grammar semua bahasa.
- Koma:regex Auditor `[A-Za-z]{2,},[A-Za-z]{2,}` atas7fields danCatatan unit;hitung occurrences dan fields impacted. Entities gt/lt:regex `&(?:gt|lt);`.
- Contoh pendek:len(split whitespace)≤6. Enrichment substantif:field contoh endswith calculation Bab dari cards_r07_latihan_bab setelah prose whitespace normalization;ID lengkap dicatat. Fondasi didefinisikan Bab1–10 setiap buku. Crossing akibat whitespace saja dihitung terpisah dengan old≤6,new>6,tidak tercatat enrichment.
- Registry:sesudah json.load,langsung `case['actual'] != case['expected']`;tidak melakukan rational normalization pada comparator. Generator melakukan canonical serialization dua sisi sebelum file ditulis.
- Graf:edges di file dicocokkan rekonstruksi Alat parser;backlinks direkomputasi dari Pemakai,forward mensyaratkan source>=target. Orientasi tidak dihitung sebagai prerequisite.
- Perubahan field:compare target parse baru versus html.escape field spec98916e3 seperti renderer historis;ini diff teks,bukan unit kualitas semantik.
- SHA2565target dibandingkan literal ledger target_hashes,review target_hashes,hasil books.target_sha256. Protected memakai dict baseline immutable1026paths.

Raw command outputs berada pada log_final.txt,cek_struktur.txt,cek_graf.txt,cek_artefak_historis.txt danverifikasi_matematis_terpilih.txt. Manifest memuat hash setiap script Auditor yang dijalankan. Rerun oleh Executor tidak berubah menjadi audit independen.
