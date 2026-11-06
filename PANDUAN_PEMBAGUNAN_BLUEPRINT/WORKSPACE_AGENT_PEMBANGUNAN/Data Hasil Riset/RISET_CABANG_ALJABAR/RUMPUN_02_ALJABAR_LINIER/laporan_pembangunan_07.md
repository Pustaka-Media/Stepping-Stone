# Laporan pembangunan Buku 07

## Hasil aktual

- Target: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 07.md`.
- Jumlah Bab: 19; Sub Bab/Brief: 104. Jumlah dihitung dari panjang daftar spec, bukan perkiraan.
- Sub Bab per Bab: 5, 5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 6, 5, 6, 5, 5, 5, 6, 6; total adalah penjumlahan daftar tersebut. Tidak ada persentase atau pembulatan.
- Catatan kosong: 0; label wajib kosong: 0. Tepat satu Brief per Sub Bab.
- Tujuh label inti berurutan; Catatan dan Keterkaitan ditulis khusus tiap topik, bukan hasil menempel ulang Tujuan/Poin/Batas.
- Judul tetap identik dengan stub. Batas lama disimpan pada `metadata.batas_cakupan` di spec; metadata tidak ditampilkan ulang dalam Markdown sesuai aturan layout.

## Pemakaian riset

Sumber konsep ditelusurkan melalui `sources` per Bab dan `research_ids` per Sub Bab. ID, URL, bagian dibaca, tingkat verifikasi, dan ambilan ada di `sumber_riset.json`; keputusan konseptual ada di `catatan_riset_r02.md`. Aplikasi campuran, jaringan, interpolasi, dan diagnosis adalah pengembangan lokal prinsip SPL, bukan klaim bahwa seluruh contoh tersebut ditemukan dalam sumber rujukan. Catatan setiap Sub Bab tersimpan dalam `catatan_keterkaitan_07.txt` dan dimasukkan melalui builder yang idempoten.

Kasus dimensi ruang kolom/nullspace yang tertukar pada salah satu bagian MIT dicatat dan tidak diteruskan. Ekstraksi PDF Purdue dan persamaan situs Gatech tidak disalin secara buta. Registry memuat cek silang contoh sumber secara terpisah dari contoh lokal.

## Hasil uji yang dijalankan

- `blueprint_tools run`: target dibuat melalui renderer setelah validasi spec, bukan ditulis manual.
- `blueprint_tools validate`: sinkronisasi target dengan spec, struktur H1/H2, nesting toggle, penomoran, label, keunikan, variasi jumlah Sub Bab, dan ID sumber lulus.
- `uji_r02.py`: 70 kasus sistem dengan pecahan rasional; 482 pemeriksaan numerik/invariansi, 0 meleset. Hitungan adalah jumlah asersi pemeriksaan, bukan jumlah seluruh digit dalam naskah.
- Untuk sistem konsisten, diuji Ap=b, Av=0 bagi setiap arah, independensi arah, dan banyak arah n−r. Gabungan syarat itu memeriksa seluruh keluarga pada sistem acuan, bukan sekadar beberapa titik.
- Untuk sistem tidak konsisten, diuji ketidaksamaan rank koefisien dan rank diperbesar.
- Invariansi RREF diuji setelah skala baris tak nol, pertukaran, dan penambahan kelipatan baris lain; termasuk sistem tidak konsisten.
- 8 spec rusak sengaja diberikan dan ditolak. Builder idempoten serta render deterministik; ekspor-balik sama dan perubahan isi target benar-benar dibaca oleh parser.
- `git diff --check` lulus.

SHA-256 target: `cf6e4b78da73c97cf7289ba97b74eb83d3b449c6411b85cf529511498496038d`.

## Batas hasil dan tindak lanjut

Hasil ini adalah pembangunan awal Buku 07 yang telah diuji lokal, bukan pengesahan audit independen seluruh Rumpun 02. Variasi jumlah Bab antarbuku belum dapat dinilai karena baru satu buku dibangun. Buku 08–11 tetap stub; peta batas/prasyaratnya disimpan tanpa mengklaim Brief telah dibuat. Cabang simbolik parameter ditulis dengan reduksi umum dan diuji pada nilai acuan; tidak ada klaim pembuktian otomatis seluruh teorema. Pratinjau EPUB/Logseq dan audit substantif independen belum dilakukan.

Ekspor membaca format Markdown kanonik yang dihasilkan pipeline ini, bukan semua dialek Markdown. Metadata tersembunyi serta peta sumber tetap memerlukan seed spec yang disimpan. Jika spec perlu dibangun kembali, jalankan builder dari dua field authoring sebelum ekspor; jangan mengarang metadata dari target saja.
