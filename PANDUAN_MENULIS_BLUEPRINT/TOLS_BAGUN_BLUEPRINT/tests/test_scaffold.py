import unittest

from helpers import make_book  # noqa: F401
from blueprint_tools import pipeline as PL
from blueprint_tools import validate as V
from blueprint_tools.model import SpecError


class ScaffoldTests(unittest.TestCase):
    def test_variable_counts_per_bab(self):
        bp = PL.scaffold(16, "Judul", 17, [5, 6, 7, 8, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 9])
        counts = [len(c.subbab) for c in bp.books[0].bab]
        self.assertEqual(counts, [5, 6, 7, 8, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 9])
        self.assertEqual(sum(counts), 5 + 6 + 7 + 8 + 5 * 12 + 9)

    def test_single_count_broadcast(self):
        bp = PL.scaffold(16, "Judul", 20, [5])
        self.assertEqual(len(bp.books[0].bab), 20)
        self.assertTrue(all(len(c.subbab) == 5 for c in bp.books[0].bab))

    def test_mismatched_counts_rejected(self):
        with self.assertRaises(SpecError):
            PL.scaffold(16, "Judul", 15, [5, 6])

    def test_scaffold_is_structurally_valid_but_unfilled(self):
        bp = PL.scaffold(16, "Judul", 15, [5])
        errs = V.errors(V.check_spec(bp))
        self.assertTrue(errs)
        self.assertTrue(any("belum diisi" in i.message for i in errs))


if __name__ == "__main__":
    unittest.main()
