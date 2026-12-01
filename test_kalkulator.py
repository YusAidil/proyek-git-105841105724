import unittest

from kalkulator import hitung


class HitungTests(unittest.TestCase):
    def test_tambah(self):
        self.assertEqual(hitung("1", 2, 3), 5)

    def test_tambah_desimal(self):
        self.assertAlmostEqual(hitung("1", 1.25, 2.5), 3.75)

    def test_kurang(self):
        self.assertEqual(hitung("2", 7, 4), 3)

    def test_kali(self):
        self.assertEqual(hitung("3", 6, 7), 42)

    def test_bagi(self):
        self.assertEqual(hitung("4", 8, 2), 4)

    def test_bagi_hasil_pecahan(self):
        self.assertAlmostEqual(hitung("4", 5, 2), 2.5)

    def test_operasi_tidak_dikenal(self):
        with self.assertRaises(ValueError):
            hitung("x", 2, 3)


if __name__ == "__main__":
    unittest.main()
