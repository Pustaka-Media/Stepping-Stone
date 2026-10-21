KRITIS: 0
TINGGI: 3
SEDANG: 3
RENDAH: 3

```markdown
TEMUAN YANG WAJIB DIPERBAIKI
============================

[T1] TINGGI — Cakupan authoring berhenti di 117/505 Brief
Lokasi   : Buku 29–33, 388 Brief yang tidak berubah substantif. Contoh jangkar:
           B29-02A (Buku 29, Bab 2, Subbab A) label `Definisi & notasi`;
           B29-02C (Buku 29, Bab 2, Subbab C) label `Tujuan`;
           B31-07A (Buku 31, Bab 7, Subbab A) label `Rumus & prosedur`;
           B32-19B (Buku 32, Bab 19, Subbab B) label `Tujuan`;
           B33-02A (Buku 33, Bab 2, Subbab A) label `Tujuan`.
Bukti    : B29-02A `Definisi & notasi` = "Notasi lokal: εi(ej)=δij." (3 kata, tanpa kalimat definisi).
           B29-02C `Tujuan` = "Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika J(v)=0 maka
           setiap εi(v)=0 sehingga v=0” pada “Double dual kanonik”."
           B32-19B `Tujuan` memuat istilah Inggris "Gate pertama memberi z=(a∧b)′" pada "AND dua tahap".
           Kelompok 388 unit itu masih memuat: 271 Tujuan formulaik "menjelaskan dasar dan konsekuensi
           langkah “…” pada “…”"; 382 Tujuan mengutip langkah prosedur apa adanya (268 di antaranya langkah 1
           unit itu sendiri); 388 Definisi yang hanya berisi "Notasi lokal: …" (median 6 kata; 227 unit ≤5
           kata, sedangkan 117 unit authored bermedian 30 kata); 233 fragmen `Contoh & latihan` (≥12 karakter)
           dipakai di lebih dari satu unit dan menjangkau 205 unit (maksimum 3 unit per fragmen); 41 unit yang
           seluruh langkah prosedurnya tanpa satu pun simbol/angka (median langkah seluruh korpus 64 karakter);
           41 Bab dengan `Batas & asumsi` identik dan 57 Bab dengan `Catatan` identik.
           Rincian angka: metrik_audit_r08.json → `perubahan_r07_ke_r08.unit_tidak_berubah_substantif = 388`,
           `mutu_field`, `duplikasi_fragmen`; bukti/cek_struktur_r08.txt §9–§12;
           bukti/ukur_prosedur_r08.txt; bukti/ukur_audit_r08.txt.
Masalah  : R08 hanya menulis 117 dari 505 Brief (23,2%). Terhadap 57 unit di luar 117 itu pun tidak ada
           perubahan isi: seluruh perbedaannya hilang bila semua spasi dibuang (`re.sub(r"\s+","",…)` identik),
           jadi 388 unit = himpunan yang sama dengan himpunan gagal R07. Tidak ada satu pun syarat kelulusan
           R08 yang terpenuhi pada tingkat buku, meskipun mutu 117 unit yang dikerjakan jauh di atas rata-rata.
Alasan wajib diperbaiki : Buku ini dipakai sebagai satu kesatuan ajar. Tiga perempat unit hanya berisi label
           notasi tanpa definisi, tanpa contoh yang bisa dikerjakan, dan dengan Tujuan yang menyalin langkah
           prosedur; pembaca tidak dapat mempelajari Bab mana pun secara utuh karena standar tiap unit berbeda.
           Pembanding gratis (Lensa 2) menyajikan definisi sebagai kalimat penuh sebelum notasi dan memberi
           contoh bernomor, sehingga naskah ini lebih tipis daripada materi gratis untuk topik yang sama.
Perbaikan : Jalankan pola authoring yang sudah terbukti pada 117 unit (lihat
           Rumpun 06/RUMPUN_06_ALJABAR_KHUSUS/cards_prioritas_r08.txt) ke 388 unit sisa, urut per buku:
           B29 70 unit, B30 69, B31 72, B32 86, B33 91. Standar wajib per unit: (a) `Definisi & notasi`
           diawali satu kalimat definisi minimal 12 kata, baru kemudian "Notasi lokal: …"; (b) `Tujuan`
           memakai verba operasional dan tidak mengutip langkah prosedur (tanpa tanda kutip “…”);
           (c) `Contoh & latihan` memuat satu contoh konkret + satu `Latihan:`, dan tidak memakai fragmen
           yang sudah dipakai unit lain; (d) `Rumus & prosedur` dua langkah, setiap langkah memuat minimal
           satu simbol/angka dan panjang >90 karakter; (e) `Batas & asumsi` menyebut field/domain/dimensi
           yang berlaku, bukan templat Bab.
Verifikasi : python3 -B skrip/ukur_audit_r08.py <snapshot> <snapshot_r07> <parse08> <parse07> <keluaran>
           harus melaporkan `unit_tidak_berubah_substantif = 0`, `definisi_hanya_notasi.total = 0`,
           `tujuan_formulaik.total = 0`, `tujuan_berkutip.total = 0`, `duplikasi_fragmen.fragmen_dipakai_
           lebih_dari_satu_unit = 0`, `langkah_tanpa_simbol.total = 0`, dan `prosedur.median_panjang_char > 90`.
Sumber   : Stacks Project, Algebra (gratis) — https://github.com/stacks/stacks-project/blob/master/algebra.tex
           (sha256 berkas fa8bb92e…, diverifikasi pada putaran R06);
           Judson, Abstract Algebra: Theory and Applications (gratis) — https://abstract.ups.edu/
           (boolean.xml sha256 3069910e…). Keduanya memakai lingkungan definisi berkalimat penuh sebelum notasi.

[T2] TINGGI — Graf keterkaitan dibekukan dan tetap belum terverifikasi
Lokasi   : Rumpun 06/RUMPUN_06_ALJABAR_KHUSUS/graf_keterkaitan_r06_29_33_r08.json (1698 edge) dan slot
           `Keterkaitan` seluruh 505 Brief Buku 29–33.
Bukti    : Artefak menyatakan sendiri: "role": "Legacy candidate edges, NOT a verified prerequisite graph.";
           "edge_classification": "UNREVIEWED_LEGACY_CANDIDATES"; "verified_prerequisite_edge_count": null;
           "reading_order_review_status": "NOT_COMPLETED"; "unreviewed_legacy_edge_count": 1698.
           Himpunan edge R08 identik dengan R07: set(E_R08) == set(E_R07) bernilai true (bukan hanya jumlahnya
           sama), padahal 174 Brief berubah isi. Sebaran: 826 edge di dalam Bab yang sama, 872 antar-Bab,
           29 lintas buku; 6 Brief tidak dipakai unit mana pun.
           Rincian: metrik_audit_r08.json → `graf`; bukti/cek_graf_r08.txt §1 dan §5;
           bukti/cek_artefak_r08_kontrak.txt §4.
Masalah  : R08 tidak menambah, menghapus, atau meninjau satu edge pun. Angka `graph1698` pada stdout build
           adalah angka warisan R07. Karena `verified_prerequisite_edge_count` masih null, tidak ada satu
           edge yang boleh dipakai sebagai prasyarat mengajar, dan urutan baca belum pernah ditinjau.
Alasan wajib diperbaiki : Slot `Alat`/`Pemakai` adalah satu-satunya penanda prasyarat dan kelanjutan di dalam
           naskah. Selama himpunan edge tidak ditinjau, dosen tidak dapat menyusun silabus berurutan dan
           pembaca mandiri tidak tahu unit mana yang harus dibaca lebih dahulu; buku berhenti menjadi
           kumpulan Brief lepas.
Perbaikan : Tinjau edge per Bab, mulai dari 826 edge intra-Bab, lalu 872 antar-Bab; hapus 29 edge lintas buku
           yang tidak punya rujukan eksplisit di `Poin bahasan`; isi `verified_prerequisite_edge_count`
           dengan bilangan bulat hasil tinjauan; ubah `unreviewed_legacy_edge_count` menjadi 0 dan
           `reading_order_review_status` menjadi COMPLETED. Setiap edge yang dipertahankan harus punya
           alasan tertulis (satu kalimat di `Pemakai` atau `Alat`).
Verifikasi : `verified_prerequisite_edge_count` berupa bilangan bulat; `unreviewed_legacy_edge_count = 0`;
           set(E_R08) ≠ set(E_R07) setelah 174 unit berubah; 0 Brief tanpa pemakai kecuali unit penutup buku.
Sumber   : tidak diperlukan verifikasi eksternal (temuan struktural internal).

[T3] TINGGI — Registry contoh tidak menguji satu pun contoh yang baru ditulis
Lokasi   : Rumpun 06/RUMPUN_06_ALJABAR_KHUSUS/registry_contoh_r06_29_33_r08.json (745 kasus) vs 117 Brief
           authored Buku 29–33.
Bukti    : Berkas registry byte-identik dengan R07 (sha256 sama:
           06f88212e856379544b510e01c27026248221a56a808899abfd9d10044eb294f). Hanya 45 unit tersentuh
           `scope`, 12 di antaranya authored (B29-05D, B29-14D, B29-14E, B29-16B, B29-16D, B30-11E,
           B30-13F, B30-17D, B31-06E, B31-17E, B32-18E, B33-11D). Dari 745 kasus, 5 kasus ber-scope
           authored yang nilai `expected`-nya muncul sebagai substring di teks unit (angka kecil seperti 6
           dan 2) — kebetulan, bukan verifikasi contoh. Kasus baru untuk contoh authored = 0.
           Contoh kasus: {"id": "tensor-basis-dim", "actual": 6, "expected": 6, "scope": "B29-05D"}.
           Rincian: metrik_audit_r08.json → `registry`; bukti/cek_artefak_r08_kontrak.txt §3.
Masalah  : Klaim `745registry` pada stdout build benar sebagai hitungan, tetapi tidak membuktikan satu pun
           angka pada 117 contoh dan latihan baru. Verifikasi numerik 111 cek yang lulus (bukti/
           verifikasi_69_r08.txt) juga tidak menyentuh 117 contoh baru itu.
Alasan wajib diperbaiki : Contoh dan latihan adalah bagian yang paling mudah salah hitung. Tanpa kasus
           registry, satu kesalahan aritmetika pada contoh baru hanya bisa tertangkap dengan pembacaan
           manual, dan tidak ada regresi yang mencegahnya kembali pada putaran berikutnya.
Perbaikan : Tambahkan minimal satu kasus registry per contoh authored (117 kasus baru, total ≥862) dengan
           `expected` dihitung dari definisi — bukan disalin dari teks contoh — memakai encoder kanonik yang
           sudah ada (rasional eksak, tanpa floating point). Beri `id` yang menyebut Brief dan operasi,
           `scope` berisi ID Brief, dan pastikan `actual == expected`.
Verifikasi : `registry.kasus ≥ 862`; `registry.byte_identik_dengan_r07 = false`; seluruh kasus
           `actual == expected`; jumlah kasus ber-scope authored ≥ 117.
Sumber   : tidak diperlukan verifikasi eksternal (temuan struktural internal).

[T4] SEDANG — Template `Orientasi` mengulang Tujuan dan Latihan, serta tidak gramatikal
Lokasi   : slot `Orientasi` pada seluruh 117 Brief authored, mis. B29-01A (Buku 29, Bab 1, Subbab A),
           B29-01B, B30-12C, B31-15C, B32-03C. Tidak ditemukan pada 388 unit sisa.
Bukti    : B29-01A `Orientasi` = "Penggunaan hasil: Menguji bilinearitas dengan residual pada masing-masing
           slot dan menolak uji linearitas gabungan yang tidak sesuai. Lanjutkan dengan tentukan
           b((1, 2), (0, 1)) lalu periksa linearitas slot kedua pada jumlah (3, 4)+(0, 1).; Catatan: …"
           Tiga cacat menimpa 117/117 unit authored sekaligus:
           (a) Orientasi memuat Tujuan kata-per-kata (117/117, case-insensitive) dan memuat Latihan verbatim
               (117/117);
           (b) pemisah slot rusak: teks diakhiri titik lalu disambung "; ", sehingga muncul ".;" pada
               117/117 unit (0 kejadian pada 388 unit sisa);
           (c) "Lanjutkan dengan" diikuti kata kerja dasar (tentukan 11, hitung 20, buktikan 16, tuliskan 6,
               gunakan 5, ganti 4, uji 4, …) pada 117/117 unit.
           Rincian: metrik_audit_r08.json → `restatement_orientasi` dan `cacat_mekanis`;
           bukti/ukur_audit_r08.txt.
Masalah  : Slot Orientasi tidak menambah informasi belajar (hanya salinan dua field lain), dan authoring R08
           memperkenalkan satu kelas kesalahan bahasa baru yang sistematis, bukan insidental.
Alasan wajib diperbaiki : `Orientasi` adalah satu-satunya petunjuk "hasil ini dipakai untuk apa". Kalimat
           "Lanjutkan dengan tentukan …" tidak baku dalam bahasa Indonesia dan merusak keterbacaan; ".;"
           adalah kesalahan tanda baca yang muncul 117 kali. Naskah yang dipakai sebagai contoh penulisan
           matematika tidak boleh memuat kesalahan sistematis seperti ini.
Perbaikan : (1) Tulis ulang `Orientasi` sebagai jembatan pemakaian, bukan salinan Tujuan: sebut unit
           berikutnya atau penerapan nyata, maksimum dua kalimat, tanpa mengulang Tujuan dan tanpa menyalin
           Latihan. (2) Perbaiki penyambung menjadi "… . Catatan: …" (satu titik, satu spasi) sehingga tidak
           ada ".;". (3) Ubah "Lanjutkan dengan <verba dasar>" menjadi "Lanjutkan dengan <verba meN->"
           (menentukan, menghitung, membuktikan, menuliskan, menggunakan, mengganti, menguji).
Verifikasi : `restatement_orientasi.total = 0`; `cacat_mekanis.pemisah_malformed_titik_titikkoma_sebelum_
           Catatan = 0`; `cacat_mekanis.lanjutkan_dengan_kata_kerja_dasar = 0`.
Sumber   : tidak diperlukan verifikasi eksternal (kaidah ejaan dan tata bahasa Indonesia).

[T5] SEDANG — `Rumus & prosedur` hampir tidak diperbaiki; 8 unit authored tetap tanpa simbol
Lokasi   : field `Rumus & prosedur` pada 106 dari 117 Brief authored. Jangkar: B29-12E (Buku 29, Bab 12,
           Subbab E), B29-16A, B30-11A, B30-17A, B31-08E, B32-07E, B33-05A, B33-05E.
Bukti    : B29-12E = "1) Expand semua arguments dalam basis dan hapus terms repeated index. 2) Sort sisa
           terms dengan signs permutasi; nilai aI menentukan seluruh map secara unik."
           B32-07E = "1) Product carrier cardinality∣B∣∣C∣. 2) Nonzero atom product harus exactly satu
           coordinate nonzero atom; power sets disjoint universes memberi restriction bijection."
           Dari 117 unit authored, hanya 11 yang field `Rumus & prosedur`-nya berubah. Delapan unit di atas
           termasuk 41 unit yang seluruh langkahnya tanpa satu pun simbol/angka; delapan langkah itu juga
           bercampur bahasa Inggris.
           Rincian: metrik_audit_r08.json → `perubahan_r07_ke_r08.rumus_berubah_pada_unit_authored = 11`
           dan `mutu_field.langkah_tanpa_simbol` (total 41; 8 authored, daftar lengkap);
           bukti/ukur_prosedur_r08.txt.
Masalah  : R08 menulis ulang Tujuan, Definisi, Batas, Contoh, dan Keterkaitan, tetapi tidak menyentuh
           prosedur. Karena itu syarat "langkah tanpa simbol 0" dan "median langkah > 90 karakter" tidak
           mungkin dipenuhi oleh konstruksi R08, bukan karena pemeriksaannya terlalu ketat.
Alasan wajib diperbaiki : `Rumus & prosedur` adalah inti buku matematika. Langkah yang berbunyi "Expand
           semua arguments … hapus terms repeated index" tidak dapat diikuti sebagai algoritma dan memaksa
           pembaca menerjemahkan istilah Inggris di tengah prosedur berbahasa Indonesia.
Perbaikan : Tulis ulang dua langkah pada 8 unit tersebut lebih dahulu, lalu 33 unit sisa yang juga tanpa
           simbol. Aturan per langkah: satu operasi matematis, memuat minimal satu simbol/angka (mis. "=",
           "Σ", "⊗", "⊆", indeks), panjang >90 karakter, memakai istilah Indonesia baku (bentangkan,
           urutkan, suku, indeks berulang, tanda permutasi, matriks blok, saling mengait, parsial).
Verifikasi : `mutu_field.langkah_tanpa_simbol.total = 0`; `prosedur.median_panjang_char > 90`;
           `prosedur.langkah_kurang_30_char = 0`; 0 token Inggris pada field `Rumus & prosedur`.
Sumber   : mathlib4 (gratis, sumber acuan notasi) — https://github.com/leanprover-community/mathlib4
           (Maschke.lean sha256 c8600c36…, Lie/Basic.lean sha256 5796f05e…, diverifikasi pada putaran R06)
           sebagai contoh prosedur yang setiap langkahnya bersimbol.

[T6] SEDANG — `Catatan` verifikasi bertemplat dan terduplikasi antarbab
Lokasi   : slot `Catatan` pada `Keterkaitan` 505 Brief Buku 29–33 dan `Catatan Subbab`; jangkar
           B29-02A, B29-02B, B29-02C (Buku 29, Bab 2) memakai kalimat yang sama.
Bukti    : "Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W." — 388 Brief memuat templat
           "Titik verifikasi Bab: …"; satu varian teks dipakai 6 unit; 57/100 Bab memiliki `Catatan` identik
           untuk semua unitnya; 113 `Catatan Subbab` sama dengan `Catatan` slot. Kata fungsi menempel angka
           ("check1+1+2") juga muncul pada templat itu.
           Rincian: bukti/cek_struktur_r08.txt §7 (201 string unik dari 505 slot; §11 untuk Catatan Subbab).
Masalah  : Slot yang seharusnya memberi pemeriksaan spesifik per unit berisi kalimat Bab yang sama. R08
           membersihkan 117 unit, tetapi 388 unit sisa tetap memakai templat, sehingga mayoritas "titik
           verifikasi" tidak memberi tahu apa yang harus diperiksa.
Alasan wajib diperbaiki : Pembaca mengira sudah ada verifikasi padahal hanya ada templat; dosen tidak bisa
           memakai catatan itu untuk mengecek pemahaman, dan naskah kehilangan satu-satunya jembatan antara
           rumus dan pemeriksaan hasil.
Perbaikan : Isi `Catatan` per unit dengan satu pemeriksaan yang benar-benar spesifik dan dapat dikerjakan
           (substitusi angka konkret, cek dimensi dengan angka unit itu, atau pemeriksaan tanda), maksimum
           dua kalimat. Hapus templat "Titik verifikasi Bab: …" dari seluruh unit; bila pemeriksaan memang
           berlaku satu Bab, pindahkan ke `Catatan Bab`. Samakan atau hapus duplikasi `Catatan Subbab` yang
           identik dengan `Catatan` slot.
Verifikasi : jumlah string unik `Catatan` slot = jumlah Brief; 0 templat "Titik verifikasi Bab:" yang
           dipakai lebih dari satu unit; 0 `Catatan Subbab` yang identik dengan `Catatan` slot.
Sumber   : tidak diperlukan verifikasi eksternal (temuan struktural internal).

[T7] RENDAH — Enam slot `Alat` berisi frasa, bukan ID Brief
Lokasi   : B29-01A, B29-02A, B30-01A, B31-01A, B32-01A, B33-01A (unit pembuka tiap buku).
Bukti    : "Alat: bekal metadata buku". Frasa yang sama muncul 6 kali; tidak ada edge yang terbentuk dari
           frasa itu. bukti/cek_struktur_r08.txt §7 ("Alat tanpa ID: 6").
Masalah  : Slot `Alat` seharusnya berisi ID Brief. Enam unit pembuka buku karena itu tidak punya prasyarat
           tertulis, dan frasa itu tidak dapat ditelusuri mesin.
Alasan wajib diperbaiki : Sedikit, tetapi merusak konsistensi skema: satu slot berisi dua jenis nilai
           berbeda (ID dan prosa), sehingga pemeriksaan otomatis harus mengecualikannya.
Perbaikan : Ganti dengan ID Brief konkret yang memang menjadi bekal (mis. unit terakhir buku sebelumnya),
           atau tulis "Alat: —" bila memang tidak ada prasyarat, dan pastikan skema menolak prosa pada slot
           `Alat`.
Verifikasi : 0 nilai `Alat` tanpa pola ID `B(29|30|31|32|33)-\d{2}[A-Z]` dan bukan "—".
Sumber   : tidak diperlukan verifikasi eksternal.

[T8] RENDAH — 70 slot `Pemakai` berisi "tidak dicatat", 65 di antaranya bukan unit penutup buku
Lokasi   : 70 Brief, mis. B29-01E (Buku 29, Bab 1), B29-07E, B29-16D, B30-02E (Buku 30, Bab 2);
           20 di antaranya termasuk 117 unit authored.
Bukti    : "Pemakai: tidak dicatat". Hanya 5 dari 70 yang merupakan unit terakhir buku (wajar tanpa pemakai);
           65 sisanya bukan. Detektor audit menyatakan 0 kasus "tidak dicatat padahal dipakai unit lain",
           sehingga stub ini memang tidak informatif, bukan salah isi.
           Rincian: bukti/cek_struktur_r08.txt §7; metrik_audit_r08.json → `mutu_field`.
Masalah  : R08 mewarisi stub ini dari R06/R07 dan tidak memperbaikinya, termasuk pada 20 unit yang ditulis
           ulang penuh.
Alasan wajib diperbaiki : `Pemakai` adalah sisi balik prasyarat; tanpa isi, enam puluh lima unit tidak
           memberi tahu pembaca ke mana hasilnya dipakai, dan peninjauan graf (T2) tidak punya titik mulai.
Perbaikan : Turunkan `Pemakai` dari edge yang sudah ditinjau pada T2; untuk unit yang benar-benar tidak
           dipakai, tulis "Pemakai: —" (bukan "tidak dicatat") agar dapat dibedakan dari slot yang belum diisi.
Verifikasi : 0 kemunculan "tidak dicatat" pada 505 Brief; 0 Brief tanpa pemakai kecuali unit penutup buku.
Sumber   : tidak diperlukan verifikasi eksternal.

[T9] RENDAH — Kata menempel simbol dan lolos dari gerbang `0glue`
Lokasi   : B29-07D (Buku 29, Bab 7, Subbab D) `Poin bahasan`; B30-12C `Rumus & prosedur`;
           B31-11E `Rumus & prosedur`; B31-15C `Rumus & prosedur`; B31-12D `Definisi & notasi`.
Bukti    : B29-07D: "… memetakan (v, w)⊗u ke(v⊗u, w⊗u)"
           B30-12C: "… inverse mengganti p, q dengan−p, −q, …"
           B31-11E: "… cekΣmi di=dim V dim W …"
           B31-15C: "1) Jika i≠j, q≠1 dan(1−q)Σa=0..n−1 q^a=1−qⁿ=0."
           B31-12D: "… multiplisitas di=dim Vi …"
           Pemeriksaan bawaan melaporkan "0glue" karena detektornya hanya menangkap kata tertentu yang
           langsung diikuti digit (mis. "dan1"), sehingga "dan(", "dengan−", "cekΣ", "ke(" lolos.
Masalah  : Gerbang mutu memberi rasa aman yang tidak sepadan: angka "0glue" benar untuk detektor itu, tetapi
           bukan bukti tidak ada gluing. Lima unit authored masih memuat gluing.
Alasan wajib diperbaiki : Gluing merusak keterbacaan rumus dan membuat pencarian teks gagal; bila dibiarkan,
           pola yang sama akan tersalin ke 388 unit berikutnya karena authoring memakai templat.
Perbaikan : Lebarkan detektor: larang huruf kecil tepat diikuti "(", "Σ", "⊗", "−", "=", kecuali notasi
           fungsi yang sudah dideklarasikan; perbaiki lima unit di atas dengan menambah spasi
           ("ke (v⊗u, w⊗u)", "dengan −p", "cek Σmi", "dan (1−q)", "d i = dim V i"). Jalankan detektor baru
           pada seluruh 505 Brief, bukan hanya unit authored.
Verifikasi : 0 kemunculan "ke(", "dengan−", "cekΣ", "dan(", ",(", "⊗(" di 505 Brief; keluaran gerbang
           memakai detektor yang diperlebar.
Sumber   : tidak diperlukan verifikasi eksternal.

SARAN OPSIONAL (TIDAK WAJIB)
============================

[S1] Lokasi: seluruh 100 Bab Buku 29–33.
     Manfaat: pembaca mandiri tahu apa yang harus dikuasai sebelum masuk Bab, dan peninjauan graf (T2)
     punya ringkasan per Bab.
     Usulan: tambahkan satu baris "Prasyarat minimal:" pada `Catatan Bab`, berisi 2–3 ID Brief dari edge
     intra-Bab yang sudah ditinjau. Tidak wajib dan tidak memengaruhi putusan kelulusan.

[S2] Lokasi: WORKSPACE_EXECUTOR/uji_perbaikan_r08.py dan gerbang build.
     Manfaat: mencegah pola template R08 (T4, T9) terulang pada 388 unit berikutnya tanpa menambah
     pemeriksaan manual.
     Usulan: tambahkan tiga assertion baru: tidak ada ".;", tidak ada "Lanjutkan dengan <verba dasar>",
     dan tidak ada fragmen `Contoh & latihan` yang dipakai lebih dari satu Brief. Tidak wajib.

[S3] Lokasi: 117 Brief authored.
     Manfaat: memudahkan penyuntingan istilah asing yang masih tersisa (64 unit memuat token Inggris).
     Usulan: tambahkan daftar istilah (glosarium) per buku berisi padanan Indonesia untuk istilah yang
     paling sering muncul (generator, complement, sign, order, pairs). Tidak wajib.
```
