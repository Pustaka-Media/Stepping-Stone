"""Uji paket atas penegak baru di `WORKSPACE_EXECUTOR/cek_sendiri.py` (amar A-12).

A-12 mewajibkan pemeriksaan baru punya uji paket di `TOLS_BAGUN_BLUEPRINT/tests`. Yang
diuji di sini adalah empat periksa universal atas field `catatan` (panjang, fragmen
terlarang termasuk CJK dan desimal bertitik, swa-rujuk, dan keikutsertaan dalam kuota R1)
serta laporan Q8g dari sidecar `topik_sintesis_b0N.json`.

Ambang Q8 dan Q8i TIDAK disentuh uji ini (T-4, dan putusan sadar Auditor di T2-3 bahwa
Q8i adalah aturan label `Keterkaitan` dan tidak diteruskan ke Catatan).
"""
import importlib.util
import json
import os
import unittest

from helpers import TOOLS_DIR  # noqa: F401  (mengatur sys.path)

EKSEKUTOR = os.path.abspath(os.path.join(
    TOOLS_DIR, "..", "WORKSPACE_AGENT_PEMBAGUNAN", "WORKSPACE_EXECUTOR"))
CEK_SENDIRI = os.path.join(EKSEKUTOR, "cek_sendiri.py")


def muat_cek_sendiri():
    if not os.path.exists(CEK_SENDIRI):
        return None
    spec = importlib.util.spec_from_file_location("cek_sendiri_uji", CEK_SENDIRI)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def buat_spec(catatan_bab="", catatan_sub="", nomor_buku=7, jumlah_bab=15):
    """Spec sintetis minimal: cukup untuk menguji periksa atas `catatan`."""
    bab = []
    for n in range(1, jumlah_bab + 1):
        subs = []
        for i, huruf in enumerate("ABCDE"):
            brief = {lab: f"Teks unik bab {n} subbab {huruf} label {lab} untuk uji "
                          f"periksa catatan dengan panjang yang memadai."
                     for lab in ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi",
                                 "Notasi", "Persamaan atau metode", "Asumsi dan batas",
                                 "Contoh penerapan", "Kesalahan umum", "Keterkaitan")}
            # Rujukan internal dibuat MUNDUR (atau bentuk Subbab) supaya satu-satunya
            # rujukan maju di spec uji ini berasal dari field `catatan` yang sedang diuji.
            internal = (f"Bab {n - 1} buku ini" if n > 1 else "Subbab A di bab ini")
            brief["Keterkaitan"] = (f"{internal} menyediakan dasar, sedangkan padanannya di "
                                    f"Buku 01 Bab 3 untuk subbab {huruf} bab {n} unik.")
            subs.append({"title": f"Subbab {huruf} bab {n} unik",
                         "catatan": catatan_sub if huruf == "A" else "",
                         "brief": brief})
        bab.append({"number": n, "title": f"Bab {n} judul unik", "catatan": catatan_bab,
                    "fokus": f"Fokus bab {n} cukup panjang untuk memenuhi ambang enam puluh.",
                    "capaian": f"Capaian bab {n} cukup panjang untuk memenuhi ambang.",
                    "batas": f"Batas bab {n} cukup panjang untuk memenuhi ambang minimum.",
                    "subbab": subs})
    return {"file_title": "Uji", "books": [{"number": nomor_buku, "title": "Buku uji",
                                            "meta": {}, "bab": bab}]}


CS = muat_cek_sendiri()


class PeriksaCatatanTests(unittest.TestCase):
    def setUp(self):
        if CS is None:
            self.skipTest("cek_sendiri.py tidak ditemukan di WORKSPACE_EXECUTOR")

    def kelas(self, temuan):
        return sorted(temuan.keys())

    def test_catatan_kosong_bukan_temuan(self):
        """Kekosongan Catatan adalah WARN milik validate.py, bukan temuan cek_sendiri."""
        temuan = CS.periksa(buat_spec(), 7)
        self.assertFalse(any(k.startswith("catatan") for k in temuan), self.kelas(temuan))

    def test_catatan_pendek_dan_fragmen_terlarang(self):
        temuan = CS.periksa(buat_spec(catatan_bab="Pendek.",
                                      catatan_sub="Catatan dengan elipsis... dan CJK 歧义 "
                                                  "serta desimal bertitik 0.5 di dalamnya."), 7)
        kelas = self.kelas(temuan)
        self.assertTrue(any(k.startswith("catatan <60 karakter") for k in kelas), kelas)
        self.assertTrue(any("elipsis" in k for k in kelas), kelas)
        self.assertTrue(any("CJK" in k for k in kelas), kelas)
        self.assertTrue(any("desimal bertitik" in k for k in kelas), kelas)

    def test_catatan_swa_rujuk_ditolak(self):
        panjang = ("Catatan bab ini menelaah batas satu sisi dan cara menolaknya secara "
                   "terukur pada Bab 7 buku ini tanpa mengulang isi subbabnya sendiri.")
        temuan = CS.periksa(buat_spec(catatan_bab=panjang), 7)
        self.assertTrue(any("swa-rujuk ke bab sendiri" in k for k in temuan), self.kelas(temuan))

        panjang_sub = ("Catatan subbab ini menjelaskan langkah pemeriksaan tabel tanda dan "
                       "menunjuk Subbab A di bab ini sebagai tempat contoh pertamanya.")
        temuan2 = CS.periksa(buat_spec(catatan_sub=panjang_sub), 7)
        self.assertTrue(any("swa-rujuk ke subbab sendiri" in k for k in temuan2),
                        self.kelas(temuan2))

    def test_catatan_bersih_memenuhi_keempat_periksa(self):
        bersih = ("Catatan bab ini menegaskan urutan kuantor pada definisi limit dan cara "
                  "memilih delta yang bergantung pada epsilon yang diberikan lebih dulu.")
        temuan = CS.periksa(buat_spec(catatan_bab=bersih, catatan_sub=bersih + " Subbabnya "
                                      "melatih bentuk yang sama pada fungsi yang berbeda."), 7)
        self.assertFalse(any(k.startswith("catatan") for k in temuan), self.kelas(temuan))

    def test_kuota_r1_tidak_dapat_diselundupkan_lewat_catatan(self):
        """Sebelum A-12, Catatan buta terhadap R1: rujukan maju dapat disembunyikan di sana."""
        # Setiap rujukan maju diberi frasanya sendiri dalam jendela -70/+25 karakter yang
        # dipakai cek_sendiri.py; jendela itu sempit, jadi satu frasa di depan empat rujukan
        # berderet akan menyala sebagai temuan frasa (keterbatasan yang sudah diketahui dan
        # tercatat di RIWAYAT_GALAT), bukan sebagai bukti penyelundupan.
        selundup = ("Catatan bab ini memakai alat yang didefinisikan pada Bab 12 buku ini, "
                    "alat yang didefinisikan pada Bab 13 buku ini, alat yang didefinisikan "
                    "pada Bab 14 buku ini, dan alat yang didefinisikan pada Bab 15 buku ini.")
        temuan = CS.periksa(buat_spec(catatan_bab=selundup), 7)
        self.assertTrue(any(k.startswith("R1 rujukan internal maju melebihi tiga per bab")
                            for k in temuan), self.kelas(temuan))
        self.assertTrue(any(k == "R1 rujukan maju tanpa frasa 'didefinisikan pada'"
                            for k in temuan) is False,
                        "frasa 'didefinisikan pada' ada, jadi kelas frasa tidak boleh menyala")


class LaporanQ8gTests(unittest.TestCase):
    def setUp(self):
        if CS is None:
            self.skipTest("cek_sendiri.py tidak ditemukan di WORKSPACE_EXECUTOR")
        self.spec_b3 = os.path.join(EKSEKUTOR, "calc_b3.json")
        self.spec_b1 = os.path.join(EKSEKUTOR, "calc_b1.json")
        if not (os.path.exists(self.spec_b3) and os.path.exists(self.spec_b1)):
            self.skipTest("spec Buku 01/03 tidak ditemukan")

    def muat(self, jalur):
        with open(jalur, encoding="utf-8") as fh:
            return json.load(fh)

    def test_buku_tanpa_bab_sintesis_dilaporkan_tidak_berlaku(self):
        baris, tidak = CS.laporan_q8g(self.muat(self.spec_b1), 1)
        self.assertTrue(any("TIDAK BERLAKU" in b for b in baris), baris)
        self.assertEqual(tidak, [])

    def test_bab_sintesis_buku_03_meliput_seluruh_topik_wajib(self):
        """Kunci regresi: celah Q8g ronde 12 (topik 11 dan 15) tidak boleh kembali."""
        baris, tidak = CS.laporan_q8g(self.muat(self.spec_b3), 3)
        self.assertEqual(tidak, [], baris[-3:])
        self.assertTrue(any("17 dari 17 topik wajib" in b for b in baris), baris[-2:])

    def test_laporan_q8g_tidak_dihitung_sebagai_temuan(self):
        """Angka `cek_sendiri.py` harus tetap dapat dibandingkan antar ronde."""
        temuan = CS.periksa(self.muat(self.spec_b3), 3)
        self.assertFalse(any(k.startswith("Q8g") for k in temuan), sorted(temuan))


if __name__ == "__main__":
    unittest.main()
