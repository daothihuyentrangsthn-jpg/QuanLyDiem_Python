
import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "sinhvien.csv"


# Doc du lieu sinh vien
def doc_du_lieu():
    danh_sach = []

    try:
        with open(CSV_PATH, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            cot_can_co = ["ma_sv", "ho_ten", "diem_python", "diem_CSDL"]

            if not reader.fieldnames or not all(cot in reader.fieldnames for cot in cot_can_co):
                print("Loi: File CSV khong dung tieu de!")
                return []

            for dong in reader:
                try:
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_CSDL"])

                    if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                        print("Diem khong hop le:", dong["ma_sv"])
                        continue

                    sinh_vien = {
                        "ma_sv": dong["ma_sv"],
                        "ho_ten": dong["ho_ten"],
                        "diem_python": diem_python,
                        "diem_CSDL": diem_csdl
                    }

                    danh_sach.append(sinh_vien)

                except (ValueError, TypeError, KeyError):
                    print("Du lieu sinh vien khong hop le!")

    except FileNotFoundError:
        print("Khong tim thay file sinhvien.csv!")

    return danh_sach


# Tinh diem trung binh
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


# Xep loai sinh vien
def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


# Hien thi danh sach va tim sinh vien diem cao nhat
def main():
    danh_sach = doc_du_lieu()

    if not danh_sach:
        print("Khong co du lieu sinh vien hop le!")
        return

    print("-" * 85)

    for sv in danh_sach:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_CSDL"]
        )

        loai = xep_loai(diem_tb)
        sv["diem_tb"] = diem_tb
        print(
            f"{sv['ho_ten']:<15}"
            f"{sv['diem_python']:<10.1f}"
            f"{sv['diem_CSDL']:<10.1f}"
            f"{diem_tb:<10.2f}"
            f"{loai}"
        )

    diem_cao_nhat = max(sv["diem_tb"] for sv in danh_sach)
    print("\nTong so sinh vien:", len(danh_sach))
    print("Diem trung binh cao nhat:", diem_cao_nhat)
    print("\nSINH VIEN CO DIEM TRUNG BINH CAO NHAT:")
    for sv in danh_sach:
        if sv["diem_tb"] == diem_cao_nhat:
            print(
                f"{sv['ma_sv']} - {sv['ho_ten']} "
                f"- Diem TB: {sv['diem_tb']:.2f}"
            )


if __name__ == "__main__":
    main()



