import os
import unittest

from helpers import REPO_ALJABAR, make_book, make_blueprint  # noqa: F401  (mengatur sys.path)
from blueprint_tools import parse as P
from blueprint_tools import render as R
from blueprint_tools.model import blueprint_from_dict, blueprint_to_dict


class RoundTripTests(unittest.TestCase):
    def test_synthetic_book_roundtrip_is_identical(self):
        book = make_book(3, [5, 6, 7, 5, 8] + [5] * 10)  # 15 bab, subbab bervariasi
        text = R.render_book(book)
        parsed = P.parse_segment(text, 0, len(text))
        self.assertEqual(R.render_book(parsed), text)
        self.assertEqual([len(b.subbab) for b in parsed.bab][:5], [5, 6, 7, 5, 8])

    def test_spec_dict_roundtrip(self):
        bp = make_blueprint([make_book(1, [5] * 15)])
        again = blueprint_from_dict(blueprint_to_dict(bp))
        self.assertEqual(R.render_file(again), R.render_file(bp))

    def test_real_repo_books_that_are_canonical_roundtrip(self):
        if not os.path.exists(REPO_ALJABAR):
            self.skipTest("Aljabar.md tidak ditemukan")
        with open(REPO_ALJABAR, encoding="utf-8") as fh:
            text = fh.read()
        layout = P.split_file(text)
        identical, drift, noncanonical = [], [], []
        for n, start, end in layout.segments:
            try:
                book = P.parse_segment(text, start, end)
            except P.ParseError:
                noncanonical.append(n)
                continue
            (identical if R.render_book(book) == text[start:end] else drift).append(n)
        # Buku 01-16 terbaca dan seluruhnya kanonik (1.0.3).
        # Buku 16 (1.0.1), Buku 17 (1.0.4), Buku 18 (1.0.5), Buku 19-20 (1.0.6), dan Buku 21-22 (ronde 21-22) sudah ditulis ulang dengan TOLS_BAGUN_BLUEPRINT; 23-24 belum.
        self.assertEqual(sorted(identical + drift), list(range(1, 23)))
        self.assertEqual(drift, [], f"drift tidak sesuai: {drift}")  # Buku 03, 06, 07, 08 dinormalkan (1.0.3)
        self.assertEqual(noncanonical, list(range(23, 25)))
        for n in (1, 2, 4, 5, 10, 11, 12, 13, 14, 15, 16):
            self.assertIn(n, identical)

    def test_parse_error_points_to_line(self):
        bad = "<details>\n<summary><strong>Buku 1: X</strong></summary>\n\n**Fokus:** a\n\nkosong\n"
        with self.assertRaises(P.ParseError) as ctx:
            P.parse_segment(bad, 0, len(bad))
        self.assertIn("baris", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
