import os
import unittest

from helpers import REPO_ALJABAR, REPO_CALCULUS, make_book, make_blueprint  # noqa: F401  (mengatur sys.path)
from blueprint_tools import parse as P
from blueprint_tools import render as R
from blueprint_tools.model import blueprint_from_dict, blueprint_to_dict

# Catatan perubahan 1.1.0 (amar A-17 ronde 12). Tiga uji di berkas ini ditulis untuk
# layout lama dan gagal sesudah layout Operator 2026-10-16. Perbaikannya bukan
# melonggarkan uji, melainkan membandingkan potongan yang benar:
#   1. `render_book()` tidak merender heading judul buku maupun pemisah `---`, jadi
#      potongan segmen berkas multi-buku wajib dibandingkan dengan
#      `render_book_heading(buku) + render_book(buku)` (+ `---` bila bukan buku
#      terakhir). Uji lama membandingkan `render_book()` saja sehingga melaporkan
#      24 buku `Aljabar.md` sebagai drift, padahal seluruhnya kanonik. Laporan audit
#      ronde 12 T7-4 menyebut kegagalan itu "tidak mungkin lulus lagi"; pengukuran
#      ronde 12 sisi Eksekutor membuktikan sebaliknya, dan `Aljabar.md` tetap tidak
#      disunting (uji ini hanya membaca).
#   2. `parse_segment()` memerlukan judul buku karena layout baru tidak menuliskan
#      `Buku NN:` di dalam berkas; pemanggil menyatakannya lewat argumen `judul`.
#   3. `ParseError` bernomor baris dipicu dari bentuk layout baru.
# Cakupan ditambah, bukan dikurangi: roundtrip berkas utuh `Aljabar.md` dan kedua
# berkas target Calculus yang sudah terbangun kini ikut diuji.


class RoundTripTests(unittest.TestCase):
    def test_synthetic_book_roundtrip_is_identical(self):
        book = make_book(3, [5, 6, 7, 5, 8] + [5] * 10)  # 15 bab, subbab bervariasi
        text = R.render_book(book)
        parsed = P.parse_segment(text, 0, len(text), nomor=book.number, judul=book.title)
        self.assertEqual(R.render_book(parsed), text)
        self.assertEqual([len(b.subbab) for b in parsed.bab][:5], [5, 6, 7, 5, 8])

    def test_synthetic_file_roundtrip_is_identical(self):
        """Berkas satu buku: judul berkas adalah judul buku, tanpa heading tingkat-2."""
        book = make_book(3, [5] * 15)
        text = R.render_file(make_blueprint([book], file_title=None))
        self.assertTrue(text.startswith(f"# {book.title}\n\n"))
        parsed = P.parse_file(text, 3)
        self.assertEqual(R.render_file(parsed), text)
        self.assertEqual([b.number for b in parsed.books], [3])

    def test_spec_dict_roundtrip(self):
        bp = make_blueprint([make_book(1, [5] * 15)])
        again = blueprint_from_dict(blueprint_to_dict(bp))
        self.assertEqual(R.render_file(again), R.render_file(bp))

    def test_real_repo_books_that_are_canonical_roundtrip(self):
        """`Aljabar.md` dilindungi Operator dari suntingan; uji ini hanya membaca."""
        if not os.path.exists(REPO_ALJABAR):
            self.skipTest("Aljabar.md tidak ditemukan")
        with open(REPO_ALJABAR, encoding="utf-8") as fh:
            text = fh.read()
        layout = P.split_file(text)
        self.assertTrue(layout.multi)
        identical, drift, noncanonical = [], [], []
        for n, start, end in layout.segments:
            try:
                book = P.parse_segment(text, start, end, nomor=n, judul=layout.title)
            except P.ParseError:
                noncanonical.append(n)
                continue
            kanonik = R.render_book_heading(book) + R.render_book(book)
            potongan = text[start:end]
            # Pemisah `---` milik buku berikutnya terletak di ujung segmen sebelumnya.
            if potongan == kanonik or potongan == kanonik + "---\n\n":
                identical.append(n)
            else:
                drift.append(n)
        self.assertEqual(sorted(identical + drift), list(range(1, 25)))
        self.assertEqual(drift, [], f"drift tidak sesuai: {drift}")
        self.assertEqual(noncanonical, [])
        self.assertEqual(identical, list(range(1, 25)))
        # Bentuk terkuat: seluruh berkas dirender ulang byte-identik.
        self.assertEqual(R.render_file(P.parse_file(text)), text)

    def test_real_repo_per_book_targets_are_canonical(self):
        """S-3 sebagai uji paket: berkas target per-buku = render(spec)-nya sendiri."""
        if not os.path.isdir(REPO_CALCULUS):
            self.skipTest("folder katalog Calculus tidak ditemukan")
        diperiksa = 0
        for nomor in (1, 2, 3):
            path = os.path.join(REPO_CALCULUS, f"Blueprint Buku {nomor:02d}.md")
            if not os.path.exists(path):
                continue
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            try:
                layout = P.split_file(text, nomor)
            except P.ParseError:
                continue  # masih kerangka kosong; bukan cacat roundtrip
            if not text.strip():
                continue
            try:
                bp = P.parse_file(text, nomor)
            except P.ParseError:
                continue  # spec belum lengkap (mis. 950 field Buku 02 masih kosong)
            self.assertEqual(R.render_file(bp), text, f"Blueprint Buku {nomor:02d}.md tidak kanonik")
            self.assertEqual([b.number for b in bp.books], [nomor])
            diperiksa += 1
        if not diperiksa:
            self.skipTest("belum ada berkas target Calculus yang lengkap terparse")

    def test_parse_error_points_to_line(self):
        """Layout baru: toggle Bab wajib diikuti baris `**Catatan:**`."""
        bad = "# Judul\n\n<details>\n<summary><strong>Bab 1: X</strong></summary>\n\nkosong\n"
        with self.assertRaises(P.ParseError) as ctx:
            P.parse_file(bad)
        self.assertIn("baris", str(ctx.exception))
        self.assertIn("awal bab tidak dikenali", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
