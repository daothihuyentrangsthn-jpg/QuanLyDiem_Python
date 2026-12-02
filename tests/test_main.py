
import unittest
import sys
from pathlib import Path

# Them thu muc src de import main
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    # Kiem tra ham tinh diem trung binh
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8, 6), 7.0)

    def test_tinh_diem_trung_binh_2(self):
        self.assertEqual(tinh_diem_trung_binh(9, 8), 8.5)

    # Kiem tra ham xep loai
    def test_xep_loai_gioi(self):
        self.assertEqual(xep_loai(8.5), "Gioi")

    def test_xep_loai_kha(self):
        self.assertEqual(xep_loai(7.0), "Kha")

    def test_xep_loai_trung_binh(self):
        self.assertEqual(xep_loai(5.5), "Trung binh")

    def test_xep_loai_yeu(self):
        self.assertEqual(xep_loai(4.0), "Yeu")


if __name__ == "__main__":
    unittest.main()
