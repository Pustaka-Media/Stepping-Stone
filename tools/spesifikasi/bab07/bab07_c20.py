# -*- coding: utf-8 -*-
"""bab07_c20.py — Bab 20 Buku 07: Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika",
    "Bab ini merangkum penggunaan diferensiasi implisit pada lingkaran, elips, dan besaran yang saling terikat "
    "dalam satu alur penyelesaian. Setiap contoh menuntut satu rangkaian kerja tetap, yaitu menetapkan cabang, "
    "menurunkan, menafsirkan, lalu memeriksa hasilnya terhadap gambar.",
    s(
        "Garis singgung dan garis normal lingkaran",
        "Pembaca mampu menentukan garis singgung dan garis normal lingkaran di satu titik melalui penurunan "
        "implisit, lalu memeriksa hubungan keduanya.",
        [
            "Penurunan x² + y² = r² yang memberi kemiringan −x/y",
            "Garis normal sebagai garis tegak lurus dengan kemiringan kebalikan berlawanan tanda",
            "Contoh x² + y² = 25 di titik (3, 4)",
        ],
        "Garis singgung adalah garis yang menyentuh kurva dengan arah kurva di titik itu, sedangkan garis normal "
        "adalah garis yang tegak lurus terhadap garis singgung di titik yang sama.",
        "Pertama hitung kemiringan melalui penurunan implisit, lalu tuliskan persamaan garis singgungnya, "
        "kemudian hitung kemiringan normal sebagai kebalikan berlawanan tanda, misalnya di (3, 4) kemiringan "
        "singgungnya −0,75 dan normalnya 4/3.",
        "Contoh: pada x² + y² = 25 di (3, 4) garis singgungnya y = −0,75x + 6,25 dan garis normalnya y = (4/3)x. "
        "Latihan: tentukan garis singgung dan normal x² + y² = 25 di titik (0, −5).",
        "Pembahasan berbatas pada lingkaran berpusat di titik asal; lingkaran bergeser ditangani dengan pola "
        "yang sama setelah persamaannya ditulis dalam bentuk baku.",
        "Subbab ini memakai Bab 3 Subbab D dan menjadi contoh baku Subbab E.",
        "Menuliskan garis normal dengan kemiringan yang sama seperti garis singgung, padahal keduanya saling "
        "tegak lurus.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 garis normal "
        "pada lingkaran.",
    ),
    s(
        "Elips: kemiringan, garis singgung, dan luas persegi panjang di dalamnya",
        "Pembaca mampu menurunkan persamaan elips secara implisit, lalu memakai hasilnya untuk menetapkan garis "
        "singgung di satu titik.",
        [
            "Penurunan x²/a² + y²/b² = 1 yang memberi kemiringan −(b²x)/(a²y)",
            "Penulisan garis singgung di satu titik pada elips",
            "Contoh x²/16 + y²/9 = 1 di titik (2, 3√3/2)",
        ],
        "Elips adalah kurva tertutup dengan dua sumbu simetri, dan kemiringannya di satu titik ditentukan oleh "
        "perbandingan kedua sumbunya. Rumus kemiringannya selalu memuat faktor b²/a².",
        "Pertama turunkan persamaannya secara implisit, lalu selesaikan dy/dx, kemudian hitung nilainya di titik "
        "yang dibahas, misalnya x²/16 + y²/9 = 1 memberi y′ = −9x/(16y).",
        "Contoh: pada x²/16 + y²/9 = 1 di titik (2, 3√3/2) kemiringannya −9(2)/(16 · 3√3/2) = −3/(4√3) ≈ "
        "−0,4330. Latihan: tentukan kemiringan elips itu di titik (4, 0) dan jelaskan hasilnya.",
        "Pembahasan tidak menghitung luas persegi panjang terbesar di dalam elips karena soal optimasi semacam "
        "itu sudah dibahas pada Buku 05 Bab 7; di sini hanya bentuk kurvanya yang dipakai.",
        "Subbab ini memakai pola Subbab A dan menjadi bahan pembanding Subbab C.",
        "Menghilangkan faktor b²/a² pada kemiringan, sehingga kemiringan elips dikira sama dengan kemiringan "
        "lingkaran berjari-jari sama.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kemiringan elips melalui diferensiasi "
        "implisit.",
    ),
    s(
        "Besaran terikat pada hukum fisika: gas dan lensa",
        "Pembaca mampu menurunkan hubungan antar-besaran pada hukum gas dan rumus lensa secara implisit, lalu "
        "menafsirkan hasilnya sebagai laju perubahan.",
        [
            "Hukum gas P V = n R T dengan dua besaran yang berubah",
            "Rumus lensa 1/f = 1/s + 1/s′ yang mengikat tiga besaran",
            "Contoh penurunan P V = k pada suhu tetap",
        ],
        "Besaran terikat pada hukum fisika adalah besaran-besaran yang dihubungkan oleh satu persamaan, sehingga "
        "perubahan satu besaran menuntut perubahan besaran lain. Turunan implisit memberi laju perubahan itu.",
        "Pertama tetapkan besaran mana yang berubah dan mana yang ditahan, lalu turunkan persamaannya secara "
        "implisit, kemudian tafsirkan hasilnya, misalnya P V = k memberi P dV + V dP = 0 sehingga dP/dV = −P/V.",
        "Contoh: pada P V = k dengan k = 200 dan P = 20, laju perubahan tekanan terhadap volume adalah −0,1 "
        "satuan per satuan volume. Latihan: turunkan rumus lensa terhadap s dengan f tetap dan tafsirkan "
        "hasilnya.",
        "Pembahasan tidak membahas satuan dan ketidakpastian pengukuran; kedua hal itu berada di luar cakupan "
        "dan tidak diulang dari buku fisika.",
        "Subbab ini memakai Bab 14 Subbab D dan menjadi contoh tafsiran pada Subbab D.",
        "Menurunkan persamaan tanpa menetapkan besaran mana yang ditahan, sehingga hasilnya memuat lebih dari "
        "satu turunan yang tidak diketahui.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 laju terikat pada hukum fisika.",
    ),
    s(
        "Laju terikat dua besaran pada satu persamaan",
        "Pembaca mampu menyelesaikan soal laju terikat dengan menurunkan persamaan pengikat terhadap waktu dan "
        "memasukkan nilai yang diketahui.",
        [
            "Penurunan persamaan pengikat terhadap waktu, bukan terhadap peubah ruang",
            "Pemasukan nilai yang diketahui untuk memperoleh laju yang ditanyakan",
            "Contoh bola mengembang dengan V = (4/3)π r³",
        ],
        "Laju terikat adalah laju perubahan satu besaran yang dihitung dari laju perubahan besaran lain melalui "
        "persamaan pengikat. Penurunannya dilakukan terhadap waktu, sehingga setiap besaran berubah terhadap "
        "waktu.",
        "Pertama tulis persamaan pengikat, lalu turunkan terhadap waktu, kemudian masukkan nilai yang diketahui "
        "dan selesaikan laju yang ditanyakan, misalnya V = (4/3)π r³ memberi dV/dt = 4π r² dr/dt.",
        "Contoh: bila jari-jari bola bertambah 0,5 cm per detik pada r = 10 cm, maka volumenya bertambah 4π(100)"
        "(0,5) = 200π ≈ 628,3 cm³ per detik. Latihan: tentukan laju perubahan sisi persegi bila luasnya "
        "bertambah 12 cm² per detik pada sisi 6 cm.",
        "Pembahasan tidak membahas soal laju terikat yang menuntut geometri rumit seperti segitiga bergerak; "
        "polanya sama dan tidak ditambah di sini.",
        "Subbab ini memakai Bab 14 Subbab D dan menjadi bahan pemeriksaan Subbab E.",
        "Menurunkan terhadap x, bukan terhadap waktu, sehingga hasilnya bukan laju perubahan terhadap waktu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.9 laju terikat.",
    ),
    s(
        "Laporan penyelesaian terpadu satu halaman",
        "Pembaca mampu menyusun laporan penyelesaian satu halaman yang memuat identitas persamaan, cabang, "
        "turunan, tafsiran, dan pemeriksaan.",
        [
            "Lima bagian laporan: persamaan, cabang, turunan, tafsiran, pemeriksaan",
            "Aturan penulisan tafsiran yang menyebut besaran dan satuannya",
            "Contoh laporan ringkas untuk soal laju terikat bola",
        ],
        "Laporan penyelesaian terpadu adalah dokumen ringkas yang memuat seluruh langkah satu soal implisit. "
        "Panjangnya satu halaman dengan lima bagian tetap, sehingga hasilnya dapat diperiksa tanpa melihat "
        "proses kerja.",
        "Pertama tulis persamaan beserta cabangnya, lalu turunkan, kemudian tafsirkan hasilnya dengan satuan, "
        "dan tutup dengan pemeriksaan, misalnya laporan bola mengembang memuat V = (4/3)π r³, dV/dt = 4π r² "
        "dr/dt, dan nilai 628,3 cm³ per detik.",
        "Contoh: laporan untuk x² + y² = 25 memuat dua cabang, kemiringan di empat titik, dan pemeriksaan "
        "terhadap gambar lingkaran. Latihan: susun laporan satu halaman untuk soal elips Subbab B.",
        "Pembahasan tidak mengatur format tipografi; yang ditetapkan hanya lima bagian dan aturan penyebutan "
        "satuan.",
        "Subbab ini menggabungkan Subbab A sampai D dan menjadi bentuk kerja Bab 21.",
        "Menuliskan tafsiran tanpa satuan, sehingga angkanya tidak dapat dibaca sebagai laju perubahan yang "
        "bermakna.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penyajian hasil soal implisit secara "
        "utuh.",
    ),
    s(
        "Kasus batas: soal terpadu yang menuntut dua cabang sekaligus",
        "Pembaca mampu menangani soal terpadu yang jawabannya berbeda pada dua cabang, lalu menyusun laporan "
        "yang memuat kedua jawaban beserta syaratnya.",
        [
            "Contoh soal yang menanyakan kemiringan pada satu nilai x dengan dua titik",
            "Penyusunan dua laporan cabang dalam satu dokumen",
            "Contoh lingkaran dan elips pada satu nilai x",
        ],
        "Soal dua cabang adalah soal yang pada satu nilai peubah bebas mempunyai dua jawaban berbeda. "
        "Penyelesaiannya menuntut kedua cabang ditulis terpisah beserta syarat pemakaiannya.",
        "Pertama cari kedua titik pada nilai x yang diberikan, lalu hitung kemiringan di masing-masing titik, "
        "kemudian tuliskan keduanya secara terpisah, misalnya pada x = 3 lingkaran memberi titik (3, 4) dan "
        "(3, −4).",
        "Contoh: pada x² + y² = 25 di x = 3 kemiringannya −0,75 di (3, 4) dan 0,75 di (3, −4), dan keduanya "
        "harus dilaporkan. Latihan: tentukan kemiringan x²/16 + y²/9 = 1 di x = 2 pada kedua titiknya.",
        "Pembahasan berhenti pada dua cabang; soal dengan tiga cabang atau lebih diperiksa dengan pola yang sama "
        "dan tidak ditambah di sini.",
        "Subbab ini menutup Bab 20 dan menyiapkan verifikasi grafik pada Bab 21.",
        "Melaporkan hanya satu cabang karena gambarnya hanya menampilkan bagian atas, sehingga jawaban menjadi "
        "tidak lengkap.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 soal implisit "
        "dengan dua cabang.",
    ),
)
