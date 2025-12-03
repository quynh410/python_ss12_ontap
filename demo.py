import csv
import os

TEN_FILE = "data.csv"


def tinh_diem_tb_xep_loai(sv):
    """Tính lại điểm trung bình và xếp loại cho 1 sinh viên."""
    diem_tb = (sv["diem_toan"] + sv["diem_ly"] + sv["diem_hoa"]) / 3
    sv["diem_tb"] = round(diem_tb, 2)

    if sv["diem_tb"] >= 8:
        sv["xep_loai"] = "Gioi"
    elif sv["diem_tb"] >= 6.5:
        sv["xep_loai"] = "Kha"
    elif sv["diem_tb"] >= 5:
        sv["xep_loai"] = "Trung Binh"
    else:
        sv["xep_loai"] = "Yeu"


def doc_file():
    """Đọc dữ liệu từ file CSV, trả về list sinh viên."""
    ds = []
    if not os.path.exists(TEN_FILE):
        return ds

    with open(TEN_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sv = {
                "id": row["id"],
                "ten": row["ten"],
                "diem_toan": float(row["diem_toan"]),
                "diem_ly": float(row["diem_ly"]),
                "diem_hoa": float(row["diem_hoa"]),
            }
            tinh_diem_tb_xep_loai(sv)
            ds.append(sv)
    return ds


def ghi_file(ds):
    """Ghi toàn bộ danh sách sinh viên ra file CSV."""
    with open(TEN_FILE, "w", encoding="utf-8", newline="") as f:
        fieldnames = [
            "id",
            "ten",
            "diem_toan",
            "diem_ly",
            "diem_hoa",
            "diem_tb",
            "xep_loai",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for sv in ds:
            writer.writerow(sv)


def hien_thi(ds):
    """1. Hiển thị danh sách sinh viên (đọc lại từ file rồi in)."""
    ds[:] = doc_file()
    if not ds:
        print("Danh sách trống hoặc chưa có file dữ liệu.")
        return

    print("{:<8} {:<20} {:<6} {:<6} {:<6} {:<7} {:<10}".format(
        "MaSV", "Ten", "Toan", "Ly", "Hoa", "DTB", "Xep loai"
    ))
    for sv in ds:
        print(
            "{:<8} {:<20} {:<6} {:<6} {:<6} {:<7} {:<10}".format(
                sv["id"],
                sv["ten"],
                sv["diem_toan"],
                sv["diem_ly"],
                sv["diem_hoa"],
                sv["diem_tb"],
                sv["xep_loai"],
            )
        )


def nhap_diem(mon):
    """Hàm nhập điểm 0-10 cho 1 môn, dùng lại nhiều chỗ."""
    while True:
        try:
            d = float(input(f"Nhập điểm {mon} (0-10): "))
            if 0 <= d <= 10:
                return d
            print("Điểm phải trong khoảng 0-10.")
        except ValueError:
            print("Vui lòng nhập số.")


def them_moi(ds):
    """2. Thêm mới sinh viên."""
    ma = input("Nhập mã SV: ").strip()

    for sv in ds:
        if sv["id"] == ma:
            print("Mã SV đã tồn tại.")
            return

    ten = input("Nhập tên SV: ").strip()
    toan = nhap_diem("Toán")
    ly = nhap_diem("Lý")
    hoa = nhap_diem("Hóa")

    sv = {
        "id": ma,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
    }
    tinh_diem_tb_xep_loai(sv)
    ds.append(sv)
    print("Đã thêm sinh viên.")


def cap_nhat(ds):
    """3. Cập nhật điểm cho 1 sinh viên theo mã."""
    ma = input("Nhập mã SV cần sửa: ").strip()
    for sv in ds:
        if sv["id"] == ma:
            print("Tìm thấy sinh viên:", sv["ten"])
            sv["diem_toan"] = nhap_diem("Toán (mới)")
            sv["diem_ly"] = nhap_diem("Lý (mới)")
            sv["diem_hoa"] = nhap_diem("Hóa (mới)")
            tinh_diem_tb_xep_loai(sv)
            print("Đã cập nhật.")
            return
    print("Không tìm thấy mã SV cần sửa.")


def xoa_sv(ds):
    """4. Xoá sinh viên theo mã."""
    ma = input("Nhập mã SV cần xoá: ").strip()
    for i, sv in enumerate(ds):
        if sv["id"] == ma:
            print("Tìm thấy sinh viên:", sv["ten"])
            xac_nhan = input("Bạn có chắc muốn xoá? (y/n): ").strip().lower()
            if xac_nhan == "y":
                ds.pop(i)
                print("Đã xoá.")
            else:
                print("Đã huỷ xoá.")
            return
    print("Không tìm thấy mã SV cần xoá.")


def tim_kiem(ds):
    """5. Tìm kiếm theo mã hoặc theo tên (gần đúng)."""
    print("1. Tìm theo mã SV")
    print("2. Tìm theo tên")
    chon = input("Chọn: ")

    ket_qua = []
    if chon == "1":
        ma = input("Nhập mã SV: ").strip()
        for sv in ds:
            if sv["id"] == ma:
                ket_qua.append(sv)
    elif chon == "2":
        tu_khoa = input("Nhập tên (hoặc 1 phần tên): ").strip().lower()
        for sv in ds:
            if tu_khoa in sv["ten"].lower():
                ket_qua.append(sv)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not ket_qua:
        print("Không tìm thấy sinh viên phù hợp.")
    else:
        hien_thi(ket_qua)


def sap_xep(ds):
    """6. Sắp xếp danh sách."""
    print("1. Sắp xếp theo điểm TB giảm dần")
    print("2. Sắp xếp theo tên A-Z")
    chon = input("Chọn: ")

    if chon == "1":
        ds.sort(key=lambda sv: sv["diem_tb"], reverse=True)
        print("Đã sắp xếp theo điểm TB giảm dần.")
    elif chon == "2":
        ds.sort(key=lambda sv: sv["ten"])
        print("Đã sắp xếp theo tên A-Z.")
    else:
        print("Lựa chọn không hợp lệ.")


def thong_ke(ds):
    """7. Thống kê số lượng từng loại học lực."""
    dem_gioi = dem_kha = dem_tb = dem_yeu = 0
    for sv in ds:
        if sv["xep_loai"] == "Gioi":
            dem_gioi += 1
        elif sv["xep_loai"] == "Kha":
            dem_kha += 1
        elif sv["xep_loai"] == "Trung Binh":
            dem_tb += 1
        else:
            dem_yeu += 1

    print("Giỏi      :", dem_gioi)
    print("Khá       :", dem_kha)
    print("Trung bình:", dem_tb)
    print("Yếu       :", dem_yeu)


def ve_bieu_do(ds):
    """8. Vẽ biểu đồ cột đơn giản (nếu có matplotlib)."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Chưa cài matplotlib, bỏ qua chức năng vẽ biểu đồ.")
        return

    dem = {"Gioi": 0, "Kha": 0, "Trung Binh": 0, "Yeu": 0}
    for sv in ds:
        dem[sv["xep_loai"]] += 1

    nhan = list(dem.keys())
    gia_tri = list(dem.values())

    plt.bar(nhan, gia_tri)
    plt.title("Thống kê xếp loại")
    plt.xlabel("Xếp loại")
    plt.ylabel("Số lượng")
    plt.show()


def luu_file(ds):
    """9. Lưu danh sách hiện tại ra file CSV."""
    ghi_file(ds)
    print("Đã lưu dữ liệu ra file", TEN_FILE)


def in_menu():
    print("\n===== QUẢN LÝ SINH VIÊN =====")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xoá sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Vẽ biểu đồ thống kê điểm TB")
    print("9. Lưu vào file CSV")
    print("0. Thoát")


def main():
    ds_sinh_vien = doc_file()

    while True:
        in_menu()
        chon = input("Nhập lựa chọn (1-10): ").strip()

        if chon == "1":
            hien_thi(ds_sinh_vien)
        elif chon == "2":
            them_moi(ds_sinh_vien)
        elif chon == "3":
            cap_nhat(ds_sinh_vien)
        elif chon == "4":
            xoa_sv(ds_sinh_vien)
        elif chon == "5":
            tim_kiem(ds_sinh_vien)
        elif chon == "6":
            sap_xep(ds_sinh_vien)
        elif chon == "7":
            thong_ke(ds_sinh_vien)
        elif chon == "8":
            ve_bieu_do(ds_sinh_vien)
        elif chon == "9":
            luu_file(ds_sinh_vien)
        elif chon == "0":
            luu_file(ds_sinh_vien)
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
