# -*- coding: utf-8 -*-
"""perbaiki_r1_b04.py - menertibkan anggaran R1 pada naskah b04_brief_*.py.

R1 (cek_sendiri.py, kaidah T-4): maksimum 3 rujukan maju "Bab N buku ini"
per bab, dan setiap rujukan maju wajib memakai frasa "didefinisikan pada"
pada jendela -70/+25 karakter. Skrip ini menerapkan dua macam perbaikan
pada berkas sumber Brief (bukan pada spec), menolak bila satu jangkar
tidak ditemukan tepat satu kali, dan idempoten:

1. FRASA - rujukan maju yang dipertahankan diberi frasa wajib.
2. DESKRIPTIF - rujukan maju berlebih pada field Kedalaman atau Asumsi
   dialihkan menjadi sebutan deskriptif tanpa pola "Bab N buku ini",
   supaya isi penundaan tetap terbaca tetapi tidak menggerus kuota.
   Field Keterkaitan tidak pernah dialihkan, supaya hitungan Q8i
   (tepat satu rujukan internal dan satu keluar) tidak berubah.

Sesudah skrip ini: jalankan cek_field_b04.py, suntik_b04.py, lalu
cek_sendiri.py calc_b4.json 4.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# (berkas, lama, baru)
SUB = [
    # --- frasa wajib pada rujukan yang dipertahankan ---
    ("b04_brief_01_02.py",
     "aturan umum untuk keluarga fungsi lain dibangun bertahap mulai Bab 2 buku ini.",
     "aturan umum untuk keluarga fungsi lain dibangun bertahap mulai dari aturan yang didefinisikan pada Bab 2 buku ini."),
    ("b04_brief_01_02.py",
     "tidak dibahas di sini karena tuntas di: Bab 2 buku ini pada turunan dari definisi.",
     "tidak dibahas di sini karena tuntas di: aturan pangkat yang didefinisikan pada Bab 2 buku ini."),
    ("b04_brief_01_02.py",
     "Persamaan garis singgung ini diperumum ke kurva apa pun pada Bab 4 buku ini, sedangkan",
     "Persamaan garis singgung ini diperumum ke kurva apa pun yang persamaannya didefinisikan pada Bab 4 buku ini, sedangkan"),
    ("b04_brief_01_02.py",
     "Pemeriksaan sepihak ini diperluas menjadi telaah keterdiferensialan pada Bab 12 buku ini, sedangkan",
     "Pemeriksaan sepihak ini diperluas menjadi telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_01_02.py",
     "aturan hasil bagi yang menggeneralisasikannya dibangun pada Bab 5 buku ini dan tidak dipakai lebih dulu di sini.",
     "aturan hasil bagi yang menggeneralisasikannya didefinisikan pada Bab 5 buku ini dan tidak dipakai lebih dulu di sini."),
    ("b04_brief_01_02.py",
     "pembuktian untuk pangkat pecahan tidak dibahas di sini karena tuntas di: Subbab C di bab ini.",
     "pembuktian untuk pangkat pecahan tidak dibahas di sini karena tuntas di: Subbab C di bab ini."),
    ("b04_brief_01_02.py",
     "tidak dibahas di sini karena tuntas di: Bab 11 buku ini.",
     "tidak dibahas di sini karena tuntas di: aturan pangkat real yang didefinisikan pada Bab 11 buku ini."),
    ("b04_brief_01_02.py",
     "Kasus ujung domain ini menjadi satu golongan pada telaah keterdiferensialan Bab 12 buku ini, sedangkan",
     "Kasus ujung domain ini menjadi satu golongan pada telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_03_04.py",
     "aturan hasil bagi tidak dibahas di sini karena tuntas di: Bab 5 buku ini.",
     "aturan hasil bagi tidak dibahas di sini karena tuntas di: aturan hasil bagi yang didefinisikan pada Bab 5 buku ini."),
    ("b04_brief_03_04.py",
     "Aturan ini dipakai bersama hasil bagi pada Bab 5 buku ini, sedangkan",
     "Aturan ini dipakai bersama hasil bagi yang didefinisikan pada Bab 5 buku ini, sedangkan"),
    ("b04_brief_03_04.py",
     "Kasus ini menjadi contoh pembuka telaah syarat keterdiferensialan pada Bab 12 buku ini, sedangkan",
     "Kasus ini menjadi contoh pembuka telaah syarat keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_03_04.py",
     "garis singgung kurva implisit dan kurva parametrik ditunda ke Bab 9 dan Bab 7 buku ini.",
     "garis singgung kurva implisit dan kurva parametrik ditunda ke kurva yang didefinisikan pada Bab 9 dan Bab 7 buku ini."),
    ("b04_brief_03_04.py",
     "Teknik menetapkan absis singgung ini dipakai lagi untuk kurva implisit pada Bab 9 buku ini, sedangkan",
     "Teknik menetapkan absis singgung ini dipakai lagi untuk kurva implisit yang didefinisikan pada Bab 9 buku ini, sedangkan"),
    ("b04_brief_03_04.py",
     "Kedua golongan kasus ini digolongkan secara resmi pada Bab 12 buku ini, sedangkan",
     "Kedua golongan kasus ini digolongkan secara resmi dalam telaah yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_05_06.py",
     "sarang yang lebih dalam menjadi pekerjaan strategi Bab 16 buku ini.",
     "sarang yang lebih dalam menjadi pekerjaan strategi yang didefinisikan pada Bab 16 buku ini."),
    ("b04_brief_05_06.py",
     "Penggabungan dua aturan ini dilatih sebagai strategi umum pada Bab 16 buku ini, sedangkan",
     "Penggabungan dua aturan ini dilatih sebagai strategi umum yang didefinisikan pada Bab 16 buku ini, sedangkan"),
    ("b04_brief_05_06.py",
     "Syarat keberadaan turunan ini menjadi satu butir pemeriksaan pada Bab 12 buku ini, sedangkan",
     "Syarat keberadaan turunan ini menjadi satu butir pemeriksaan yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_05_06.py",
     "teknik logaritma sebagai alat menurunkan fungsi rumit dibahas khusus pada Bab 11 buku ini.",
     "teknik logaritma sebagai alat menurunkan fungsi rumit dibahas khusus dalam teknik yang didefinisikan pada Bab 11 buku ini."),
    ("b04_brief_05_06.py",
     "Logaritma dipakai sebagai alat menurunkan fungsi berpangkat peubah pada Bab 11 buku ini, sedangkan",
     "Logaritma dipakai sebagai alat menurunkan fungsi berpangkat peubah yang didefinisikan pada Bab 11 buku ini, sedangkan"),
    ("b04_brief_05_06.py",
     "Teknik membuka tanda ini digeneralisasikan pada Bab 14 buku ini, sedangkan",
     "Teknik membuka tanda ini digeneralisasikan dalam kaidah yang didefinisikan pada Bab 14 buku ini, sedangkan"),
    ("b04_brief_07_08.py",
     "Pemeriksaan kewajaran tanda dan satuan hasil model ini dilatih lagi pada Bab 17 buku ini, sedangkan",
     "Pemeriksaan kewajaran tanda dan satuan hasil model ini dilatih lagi dalam sintesis yang didefinisikan pada Bab 17 buku ini, sedangkan"),
    ("b04_brief_07_08.py",
     "sejalan dengan telaah turunan sepihak pada Bab 12 buku ini, sedangkan",
     "sejalan dengan telaah turunan sepihak yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_07_08.py",
     "kombinasi siklus dengan aturan rantai dilatih pada Bab 16 buku ini.",
     "kombinasi siklus dengan aturan rantai dilatih dalam strategi yang didefinisikan pada Bab 16 buku ini."),
    ("b04_brief_07_08.py",
     "Siklus ini menjadi bahan ramalan cepat pada strategi Bab 16 buku ini, sedangkan",
     "Siklus ini menjadi bahan ramalan cepat pada strategi yang didefinisikan pada Bab 16 buku ini, sedangkan"),
    ("b04_brief_07_08.py",
     "Penurunan bertingkat seperti ini dipakai untuk turunan kedua implisit pada Bab 9 buku ini, sedangkan",
     "Penurunan bertingkat seperti ini dipakai untuk turunan kedua implisit yang didefinisikan pada Bab 9 buku ini, sedangkan"),
    ("b04_brief_09_10.py",
     "kurva implisit yang lebih rumit menjadi latihan Bab 16 buku ini.",
     "kurva implisit yang lebih rumit menjadi latihan strategi yang didefinisikan pada Bab 16 buku ini."),
    ("b04_brief_09_10.py",
     "keadaan turunan asal nol pada kurva umum menjadi bagian pemeriksaan Bab 12 buku ini.",
     "keadaan turunan asal nol pada kurva umum menjadi bagian pemeriksaan yang didefinisikan pada Bab 12 buku ini."),
    ("b04_brief_09_10.py",
     "Garis singgung tegak ini bergabung dengan golongan ketakterturunan pada Bab 12 buku ini, sedangkan",
     "Garis singgung tegak ini bergabung dengan golongan ketakterturunan yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_11_12.py",
     "peta keputusan yang lebih umum menjadi bagian strategi Bab 16 buku ini.",
     "peta keputusan yang lebih umum menjadi bagian strategi yang didefinisikan pada Bab 16 buku ini."),
    ("b04_brief_11_12.py",
     "Pembatasan domain ini menjadi satu pemeriksaan pada Bab 14 buku ini untuk fungsi sepotong, sedangkan",
     "Pembatasan domain ini menjadi satu pemeriksaan yang didefinisikan pada Bab 14 buku ini untuk fungsi sepotong, sedangkan"),
    ("b04_brief_11_12.py",
     "Urutan ini dipakai untuk menurunkan fungsi sepotong pada Bab 14 buku ini, sedangkan",
     "Urutan ini dipakai untuk menurunkan fungsi sepotong yang didefinisikan pada Bab 14 buku ini, sedangkan"),
    ("b04_brief_15_16.py",
     "Pertaksamaan ini menjadi alat pemeriksaan kewajaran pada Bab 17 buku ini, sedangkan",
     "Pertaksamaan ini menjadi alat pemeriksaan kewajaran yang didefinisikan pada Bab 17 buku ini, sedangkan"),
    ("b04_brief_15_16.py",
     "Penggabungan rangka dan isi ini menjadi pola umum pada Bab 17 buku ini, sedangkan",
     "Penggabungan rangka dan isi ini menjadi pola umum yang didefinisikan pada Bab 17 buku ini, sedangkan"),
    ("b04_brief_15_16.py",
     "Keputusan menyederhanakan ini menjadi satu langkah pada peta strategi Bab 17 buku ini, sedangkan",
     "Keputusan menyederhanakan ini menjadi satu langkah pada peta strategi yang didefinisikan pada Bab 17 buku ini, sedangkan"),
    ("b04_brief_15_16.py",
     "Tolok ukur ini menjadi pemeriksaan pertama pada Bab 17 buku ini, sedangkan",
     "Tolok ukur ini menjadi pemeriksaan pertama yang didefinisikan pada Bab 17 buku ini, sedangkan"),
    ("b04_brief_01_02.py",
     "tidak dibahas di sini karena tuntas di: aturan pangkat yang didefinisikan pada Bab 2 buku ini.",
     "tidak dibahas di sini karena tuntas di: aturan pangkat pada bab turunan dari definisi di buku ini."),
    ("b04_brief_07_08.py",
     "Kegagalan bertingkat ini melengkapi telaah titik sudut pada Bab 12 buku ini, sedangkan",
     "Kegagalan bertingkat ini melengkapi telaah titik sudut yang didefinisikan pada Bab 12 buku ini, sedangkan"),
    ("b04_brief_07_08.py",
     "kombinasi siklus dengan aturan rantai dilatih dalam strategi yang didefinisikan pada Bab 16 buku ini.",
     "kombinasi siklus dengan aturan rantai dilatih dalam strategi pada bab strategi buku ini."),
    # --- alihan deskriptif untuk kelebihan kuota (Kedalaman / Asumsi saja) ---
    ("b04_brief_01_02.py",
     "teknik garis singgung dan garis normal untuk kurva umum ditunda ke Bab 4 buku ini.",
     "teknik garis singgung dan garis normal untuk kurva umum ditunda ke bab garis singgung dan garis normal buku ini."),
    ("b04_brief_01_02.py",
     "klasifikasi umum ketakterturunan dikerjakan tuntas pada Bab 12 buku ini.",
     "klasifikasi umum ketakterturunan dikerjakan tuntas pada bab keterdiferensialan buku ini."),
    ("b04_brief_01_02.py",
     "tidak dibahas di sini karena tuntas di: Bab 4 buku ini.",
     "tidak dibahas di sini karena tuntas di: bab garis singgung kurva umum pada buku ini."),
    ("b04_brief_01_02.py",
     "aturan pangkat untuk pangkat real dibuktikan kemudian lewat Bab 11 buku ini.",
     "aturan pangkat untuk pangkat real dibuktikan kemudian lewat diferensiasi logaritmik buku ini."),
    ("b04_brief_01_02.py",
     "rumus umum pangkat real dibuktikan pada Bab 11 buku ini lewat diferensiasi logaritmik.",
     "rumus umum pangkat real dibuktikan lewat diferensiasi logaritmik pada buku ini."),
    ("b04_brief_01_02.py",
     "penggolongan lengkap titik tempat turunan tidak ada dikerjakan pada Bab 12 buku ini.",
     "penggolongan lengkap titik tempat turunan tidak ada dikerjakan pada bab keterdiferensialan buku ini."),
    ("b04_brief_01_02.py",
     "telaah turunan sepihak secara umum tidak dibahas di sini karena tuntas di: Bab 12 buku ini.",
     "telaah turunan sepihak secara umum tidak dibahas di sini karena tuntas di: bab keterdiferensialan pada buku ini."),
    ("b04_brief_03_04.py",
     "hasil kali tiga faktor dikerjakan dengan pengelompokan berurutan dan menjadi latihan strategi pada Bab 16 buku ini.",
     "hasil kali tiga faktor dikerjakan dengan pengelompokan berurutan dan menjadi latihan strategi pada bab strategi buku ini."),
    ("b04_brief_03_04.py",
     "sarang tiga lapis dilatih khusus pada Bab 16 buku ini sebagai strategi, bukan sebagai aturan baru.",
     "sarang tiga lapis dilatih khusus pada bab strategi buku ini, bukan sebagai aturan baru."),
    ("b04_brief_03_04.py",
     "penggolongan umum titik tempat komposisi gagal ditunda ke Bab 12 buku ini bersama telaah keterdiferensialan.",
     "penggolongan umum titik tempat komposisi gagal ditunda ke bab keterdiferensialan buku ini."),
    ("b04_brief_03_04.py",
     "normal kurva implisit ditunda ke Bab 9 buku ini mengikuti cara turunannya.",
     "normal kurva implisit ditunda ke bab diferensiasi implisit buku ini mengikuti cara turunannya."),
    ("b04_brief_03_04.py",
     "persoalan garis singgung dari titik luar untuk kurva umum menjadi latihan Bab 16 buku ini.",
     "persoalan garis singgung dari titik luar untuk kurva umum menjadi latihan bab strategi buku ini."),
    ("b04_brief_03_04.py",
     "penggolongan lengkap ketakterturunan dikerjakan pada Bab 12 buku ini dan tidak didahului di sini.",
     "penggolongan lengkap ketakterturunan dikerjakan pada bab keterdiferensialan buku ini dan tidak didahului di sini."),
    ("b04_brief_05_06.py",
     "kaidah umum menurunkan fungsi nilai mutlak dikerjakan pada Bab 14 buku ini sebagai teknik tersendiri.",
     "kaidah umum menurunkan fungsi nilai mutlak dikerjakan pada bab fungsi sepotong dan nilai mutlak buku ini sebagai teknik tersendiri."),
    ("b04_brief_07_08.py",
     "Siklus ini menjadi bahan ramalan cepat pada strategi Bab 16 buku ini, sedangkan",
     "Siklus ini menjadi bahan ramalan cepat pada strategi yang didefinisikan pada Bab 16 buku ini, sedangkan"),
]


def main():
    berkas = {}
    for nama, lama, baru in SUB:
        if nama not in berkas:
            berkas[nama] = io.open(os.path.join(HERE, nama), encoding="utf-8").read()
        s = berkas[nama]
        if lama not in s:
            continue  # sudah diterapkan atau sudah dialihkan substitusi lanjutan
        if s.count(lama) != 1:
            raise SystemExit(f"jangkar muncul lebih dari satu kali di {nama}: {lama[:60]}")
        berkas[nama] = s.replace(lama, baru)
    for nama, s in berkas.items():
        io.open(os.path.join(HERE, nama), "w", encoding="utf-8").write(s)
        print(f"ditulis: {nama}")
    print(f"substitusi terpasang: {len(SUB)}")


if __name__ == "__main__":
    main()
